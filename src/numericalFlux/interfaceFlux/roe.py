import numpy as np
from physics.conversions import convertConservativeToPrimitive

from ..averaging import computeAveragedFlux

def computeRoeFlux(leftState, rightState, direction, gamma):
    rho_L, u_L, v_L, p_L = convertConservativeToPrimitive(leftState, gamma)
    rho_R, u_R, v_R, p_R = convertConservativeToPrimitive(rightState, gamma)

    E_L = leftState[3]
    E_R = rightState[3]

    H_L = (E_L + p_L) / rho_L
    H_R = (E_R + p_R) / rho_R

    sqrtRho_L = np.sqrt(rho_L)
    sqrtRho_R = np.sqrt(rho_R)

    denominator = sqrtRho_L + sqrtRho_R

    rhoTilde = sqrtRho_L * sqrtRho_R
    uTilde = (sqrtRho_L * u_L + sqrtRho_R * u_R) / denominator
    vTilde = (sqrtRho_L * v_L + sqrtRho_R * v_R) / denominator
    HTilde = (sqrtRho_L * H_L + sqrtRho_R * H_R) / denominator
    velocitySquared = uTilde**2 + vTilde**2
    aTilde = np.sqrt((gamma - 1.0) * (HTilde - 0.5 * velocitySquared))

    if direction == 'x':
        un_L = u_L
        un_R = u_R
        unTilde = uTilde

        ut_L = v_L
        ut_R = v_R
        utTilde = vTilde

    elif direction == 'y':
        un_L = v_L
        un_R = v_R
        unTilde = vTilde

        ut_L = u_L
        ut_R = u_R
        utTilde = uTilde

    lambda1 = unTilde - aTilde
    lambda2 = unTilde
    lambda3 = unTilde
    lambda4 = unTilde + aTilde

    epsilon = 0.1 * aTilde
    def entropyFix(lam):
        return np.where(np.abs(lam) < epsilon, 0.5 * (lam**2 / epsilon + epsilon), np.abs(lam))

    lambda1 = entropyFix(lambda1)
    lambda2 = entropyFix(lambda2)
    lambda3 = entropyFix(lambda3)
    lambda4 = entropyFix(lambda4)

    deltaRho = rho_R - rho_L
    deltaUn = un_R - un_L
    deltaUt = ut_R - ut_L
    deltaP = p_R - p_L

    alpha1 = (deltaP - rhoTilde * aTilde * deltaUn) / (2.0 * aTilde**2)
    alpha2 = (deltaRho - deltaP / aTilde**2)
    alpha3 = rhoTilde * deltaUt
    alpha4 = (deltaP + rhoTilde * aTilde * deltaUn) / (2.0 * aTilde**2)

    if direction == 'x':
        r1 = np.array([
            np.ones_like(unTilde),
            uTilde - aTilde,
            vTilde,
            HTilde - unTilde * aTilde
        ])

        r2 = np.array([
            np.ones_like(unTilde),
            uTilde,
            vTilde,
            0.5 * velocitySquared
        ])

        r3 = np.array([
            np.zeros_like(unTilde),
            np.zeros_like(unTilde),
            np.ones_like(unTilde),
            vTilde
        ])

        r4 = np.array([
            np.ones_like(unTilde),
            uTilde + aTilde,
            vTilde,
            HTilde + unTilde * aTilde
        ])
    else:
        r1 = np.array([
            np.ones_like(unTilde),
            uTilde,
            vTilde - aTilde,
            HTilde - unTilde * aTilde
        ])

        r2 = np.array([
            np.ones_like(unTilde),
            uTilde,
            vTilde,
            0.5 * velocitySquared
        ])

        r3 = np.array([
            np.zeros_like(unTilde),
            np.ones_like(unTilde),
            np.zeros_like(unTilde),
            uTilde
        ])

        r4 = np.array([
            np.ones_like(unTilde),
            uTilde,
            vTilde + aTilde,
            HTilde + unTilde * aTilde
        ])
        
    dissipation = (lambda1 * alpha1 * r1 + lambda2 * alpha2 * r2 + lambda3 * alpha3 * r3 + lambda4 * alpha4 * r4)

    flux = computeAveragedFlux(leftState, rightState, direction, gamma)

    roeFlux = flux - 0.5 * dissipation

    return roeFlux