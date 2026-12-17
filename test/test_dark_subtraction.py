import datetime
from types import SimpleNamespace

import numpy

from pyallsky.imageprocessor import AllSkyDeviceConfiguration, AllSkyImageProcessor


def frame(value):
    data = numpy.full((480, 640), value, dtype=numpy.uint16)
    return SimpleNamespace(exposure=30.0, timestamp=datetime.datetime(2026, 12, 8), data=data.tobytes())


def test_dark_above_light_clips_to_zero():
    config = AllSkyDeviceConfiguration(device=None, exposure=30.0, dark=True, debayer=False, grayscale=False,
                                       postprocess=False, rotate180=False, overlay=False, heating=False)
    light = numpy.full((480, 640), 1000, dtype=numpy.uint16)
    light[0, 0] = 900
    image = frame(0)
    image.data = light.tobytes()

    data = AllSkyImageProcessor('tst', image, config, dark=frame(950)).data

    assert data.dtype == numpy.uint16
    assert data[0, 0] == 0
    assert data[1, 1] == 50


if __name__ == '__main__':
    test_dark_above_light_clips_to_zero()
    print('ok')
