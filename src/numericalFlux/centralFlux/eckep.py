import numpy as np

from physics.conversions import convertConservativeToPrimitive

# TODO: Function under development!
def computeECKEPFlux(solution, direction, ghostCellCount, gamma):
    ng = ghostCellCount
    primitive = convertConservativeToPrimitive(solution, gamma)

    if direction == 'x':
        U_i = solution[:, :-1, ng:-ng]
        U_ip1 = solution[:, 1:, ng:-ng] 
        V_i = primitive[:, :-1, ng:-ng]     
        V_ip1 = primitive[:, 1:, ng:-ng]
    else:
        U_i = solution[:, ng:-ng, :-1]
        U_ip1 = solution[:, ng:-ng, 1:]
        V_i = primitive[:, ng:-ng, :-1]
        V_ip1 = primitive[:, ng:-ng, 1:]

    rho_i, u_i, v_i, p_i = V_i
    rho_ip1, u_ip1, v_ip1, p_ip1 = V_ip1

    E_i = U_i[3]
    E_ip1 = U_ip1[3]

    e_i = E_i / rho_i
    e_ip1 = E_ip1 / rho_ip1
    
    s_i = np.log(p_i / (rho_i ** gamma))
    s_ip1 = np.log(p_ip1 / (rho_ip1 ** gamma))
    
    psi_i = rho_i * u_i
    psi_ip1 = rho_ip1 * u_ip1

    H_i = e_i + p_i / rho_i
    H_ip1 = e_ip1 + p_ip1 / rho_ip1

    rhoBar = 0.5 * (rho_i + rho_ip1)
    uBar   = 0.5 * (u_i + u_ip1)
    rhouBar = 0.5 * (rho_i * u_i + rho_ip1 * u_ip1)
    vBar   = 0.5 * (v_i + v_ip1)
    rhovBar = 0.5 * (rho_i * v_i + rho_ip1 * v_ip1)
    HBar   = 0.5 * (H_i + H_ip1)
    pBar   = 0.5 * (p_i + p_ip1)

    if direction == 'x':
        C = rhoBar * uBar
        Mx = rhoBar * uBar * uBar + pBar
        My = rhoBar * vBar * uBar
        E = rhoBar * uBar * HBar
    else:
        C = rhoBar * vBar
        Mx = rhoBar * uBar * vBar
        My = rhoBar * vBar * vBar + pBar
        E = rhoBar * vBar * HBar

    flux = np.zeros_like(U_i)
    flux[0] = C
    flux[1] = Mx
    flux[2] = My
    flux[3] = E

    return flux