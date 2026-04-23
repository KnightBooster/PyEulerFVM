from .IsentropicVortex.case import getCaseConfig as getIsentropicVortex
from .KHInstability.case import getCaseConfig as getKHInstability
from .RTInstability.case import getCaseConfig as getRTInstability
from .ShuOsher.case import getCaseConfig as getShuOsher
from .SodShockTube.case import getCaseConfig as getSodShockTube
from .TGVortex.case import getCaseConfig as getTGVortex
from .UniformAdvection.case import getCaseConfig as getUniformAdvection
from .UniformFlow.case import getCaseConfig as getUniformFlow

testCases = {
    'IsentropicVortex': getIsentropicVortex,
    'KHInstability': getKHInstability,
    'RTInstability': getRTInstability,
    'ShuOsher': getShuOsher,
    'SodShockTube': getSodShockTube,
    'TGVortex': getTGVortex,
    'UniformAdvection': getUniformAdvection,
    'UniformFlow': getUniformFlow
}

def importTestCaseConfig(caseName):
    if caseName in testCases:
        return testCases[caseName]()
    else:
        raise ValueError(f"Test case '{caseName}' not found. Please check the case name and try again.")