import numpy as np

def minMod(slopeRatio):
    return np.maximum(0.0, np.minimum(1.0, slopeRatio))

def vanLeer(slopeRatio):
    return (slopeRatio + np.abs(slopeRatio)) / (1.0 + np.abs(slopeRatio))

def superbee(slopeRatio):
    return np.maximum(0.0, np.minimum(2*slopeRatio, 1.0), np.minimum(slopeRatio, 2.0))

def mcLimiter(slopeRatio):
    return np.maximum(0.0, np.minimum((1+slopeRatio)/2.0, 2.0, 2*slopeRatio))

def vanAlbada(slopeRatio):
    return (slopeRatio**2 + slopeRatio) / (1 + slopeRatio**2)

slopeLimiterTypes = {
    "minMod": minMod,
    "vanLeer": vanLeer,
    "superbee": superbee,
    "mclimiter": mcLimiter,
    "vanAlbada": vanAlbada,
}
