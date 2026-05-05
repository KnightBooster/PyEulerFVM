import numpy as np

from physics.conversions import convertConservativeToPrimitive

def computeFourthOrderKEPFlux(solution, direction, ghostCellCount, gamma):
    ng = ghostCellCount
    primitive = convertConservativeToPrimitive(solution, gamma)

    if direction == 'x':
        U_im1 = solution[:, :-3, ng:-ng]
        U_i   = solution[:, 1:-2, ng:-ng]
        U_ip1 = solution[:, 2:-1, ng:-ng]
        U_ip2 = solution[:, 3:, ng:-ng]

        V_im1 = primitive[:, :-3, ng:-ng]
        V_i   = primitive[:, 1:-2, ng:-ng]
        V_ip1 = primitive[:, 2:-1, ng:-ng]
        V_ip2 = primitive[:, 3:, ng:-ng]
    else:
        U_im1 = solution[:, ng:-ng, :-3]
        U_i   = solution[:, ng:-ng, 1:-2]
        U_ip1 = solution[:, ng:-ng, 2:-1]
        U_ip2 = solution[:, ng:-ng, 3:]
        
        V_im1 = primitive[:, ng:-ng, :-3]
        V_i   = primitive[:, ng:-ng, 1:-2]
        V_ip1 = primitive[:, ng:-ng, 2:-1]
        V_ip2 = primitive[:, ng:-ng, 3:]

    rho_im1, u_im1, v_im1, p_im1 = V_im1
    rho_i,   u_i,   v_i,   p_i   = V_i
    rho_ip1, u_ip1, v_ip1, p_ip1 = V_ip1
    rho_ip2, u_ip2, v_ip2, p_ip2 = V_ip2

    # 4th-order face values
    rhoBar = (-1/16)*rho_im1 + (9/16)*rho_i + (9/16)*rho_ip1 - (1/16)*rho_ip2
    uBar   = (-1/16)*u_im1   + (9/16)*u_i   + (9/16)*u_ip1   - (1/16)*u_ip2
    vBar   = (-1/16)*v_im1   + (9/16)*v_i   + (9/16)*v_ip1   - (1/16)*v_ip2
    pBar   = (-1/16)*p_im1   + (9/16)*p_i   + (9/16)*p_ip1   - (1/16)*p_ip2
    
    E_im1 = U_im1[3]
    E_i = U_i[3]
    E_ip1 = U_ip1[3]
    E_ip2 = U_ip2[3]

    e_im1 = E_im1 / rho_im1
    e_i = E_i / rho_i
    e_ip1 = E_ip1 / rho_ip1
    e_ip2 = E_ip2 / rho_ip2

    H_im1 = e_im1 + p_im1 / rho_im1
    H_i = e_i + p_i / rho_i
    H_ip1 = e_ip1 + p_ip1 / rho_ip1
    H_ip2 = e_ip2 + p_ip2 / rho_ip2

    rhoBar = (-1/16)*rho_im1 + (9/16)*rho_i + (9/16)*rho_ip1 - (1/16)*rho_ip2
    uBar   = (-1/16)*u_im1   + (9/16)*u_i   + (9/16)*u_ip1   - (1/16)*u_ip2
    vBar   = (-1/16)*v_im1   + (9/16)*v_i   + (9/16)*v_ip1   - (1/16)*v_ip2
    pBar   = (-1/16)*p_im1   + (9/16)*p_i   + (9/16)*p_ip1   - (1/16)*p_ip2
    HBar   = (-1/16)*H_im1   + (9/16)*H_i   + (9/16)*H_ip1   - (1/16)*H_ip2

    strict_uBar = 0.5 * (u_i + u_ip1)
    strict_vBar = 0.5 * (v_i + v_ip1)
    
    if direction == 'x':
        C = rhoBar * uBar
        Mx = rhoBar * uBar * strict_uBar + pBar
        My = rhoBar * vBar * strict_uBar
        E = rhoBar * uBar * HBar
    else:
        C = rhoBar * vBar
        Mx = rhoBar * uBar * strict_vBar
        My = rhoBar * vBar * strict_vBar + pBar
        E = rhoBar * vBar * HBar

    flux = np.zeros_like(U_i)
    flux[0] = C
    flux[1] = Mx
    flux[2] = My
    flux[3] = E

    return flux