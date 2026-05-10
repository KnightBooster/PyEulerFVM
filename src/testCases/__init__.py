from .IsentropicVortex.case import getCaseConfig as getIsentropicVortex
from .KHInstability.case import getCaseConfig as getKHInstability
from .KHInstability2.case import getCaseConfig as getKHInstability2
from .RTInstability.case import getCaseConfig as getRTInstability
from .ShuOsher.case import getCaseConfig as getShuOsher
from .SodShockTube.case import getCaseConfig as getSodShockTube
from .TGVortex.case import getCaseConfig as getTGVortex
from .UniformAdvection.case import getCaseConfig as getUniformAdvection
from .UniformFlow.case import getCaseConfig as getUniformFlow

testCases = {
    1: {
        'name': 'SodShockTube',
        'displayName': 'Sod Shock Tube',
        'dimension': '1D',
        'caseConfigFunction': getSodShockTube,
    },
    2: {
        'name': 'ShuOsher',
        'displayName': 'Shu-Osher Problem',
        'dimension': '1D',
        'caseConfigFunction': getShuOsher,
    },
    3: {
        'name': 'RTInstability',
        'displayName': 'Rayleigh-Taylor Instability',
        'dimension': '2D',
        'caseConfigFunction': getRTInstability,
    },
    4: {
        'name': 'TGVortex',
        'displayName': 'Taylor-Green Vortex',
        'dimension': '2D',
        'caseConfigFunction': getTGVortex,
    },
    5: {
        'name': 'KHInstability',
        'displayName': 'Kelvin-Helmholtz Instability',
        'dimension': '2D',
        'caseConfigFunction': getKHInstability,
    },
    6: {
        'name': 'IsentropicVortex',
        'displayName': 'Isentropic Vortex',
        'dimension': '2D',
        'caseConfigFunction': getIsentropicVortex,
    },
    7: {
        'name': 'KHInstability2',
        'displayName': 'Kelvin-Helmholtz Instability',
        'dimension': '2D',
        'caseConfigFunction': getKHInstability2,
    },
}

def importTestCaseConfig(caseName):
    for case in testCases.values():
        if case['name'] == caseName:
            return case['caseConfigFunction']()
    raise ValueError(f"Test case '{caseName}' not found. Please check the case name and try again.")