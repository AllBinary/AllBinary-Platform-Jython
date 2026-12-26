# -*- coding: utf-8 -*-
# Generated Code Do Not Modify
# package org.allbinary.graphics.opengles

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

import math
from ab.java.lang.JavaRuntimeStatic import java_divide
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import java_substring, java_last_index_of, java_split, java_get_bytes, java_new_string, java_int_to_string
from ab.java.lang.JavaRuntimeStatic import java_fmax, java_fmin


class BaseAdaptiveQuality(object):

    def _init_fields(self):
        self.QUALITY = " quality="
        self.CACHED = " cached="
        self.START_METHOD = "start"
        self.MEASURED = " measured="
        self.SCENE = " scene="
        self.DEMO = "demo"
        self.AVERAGE_MS = " averageMs="
        self.TARGET_MS = " targetMs="
        self.LATE_PERCENT = " latePercent="
        self.STABLE = " stable="
        self.NEXT_LAUNCH = " nextLaunch="
        self.MEASURE_METHOD = "measure"
        self.sampler = FrameQuality()
        if "source" not in vars(self): self.source = None
        if "tag" not in vars(self): self.tag = None
        if "saved" not in vars(self): self.saved = 0
        if "qualityLevel_field" not in vars(self): self.qualityLevel_field = 0
        if "reportedStable" not in vars(self): self.reportedStable = False
        if "lastScene" not in vars(self): self.lastScene = 0
        if "pendingLegacy" not in vars(self): self.pendingLegacy = False
    

    @java_hints(source="BaseRenderQualitySource", tag="str")
    def __init__(self, source, tag):
        BaseAdaptiveQuality._init_fields(self)
        self.source = source
        self.tag = tag
    

    @java_hints(saved="int")
    def restore(self, saved):
        from ab.org.allbinary.graphics.opengles.FrameQuality import FrameQuality
        from ab.org.allbinary.graphics.opengles.FrameQuality import FrameQuality
        from ab.org.allbinary.graphics.opengles.FrameQuality import FrameQuality
        self.saved = saved
        self.qualityLevel_field = (saved if saved >= FrameQuality.LEGACY and saved <= FrameQuality.ULTRA else FrameQuality.ULTRA)
    

    @java_hints(level="int")
    def save(self, level):
        pass
    

    def qualityLevel(self):
        return self.qualityLevel_field
    

    def legacy(self):
        from ab.org.allbinary.graphics.opengles.FrameQuality import FrameQuality
        return self.qualityLevel_field == FrameQuality.LEGACY
    

    @java_hints(maximum="int")
    def start(self, maximum):
        from ab.org.allbinary.graphics.opengles.FrameQuality import FrameQuality
        from ab.org.allbinary.graphics.opengles.FrameQuality import FrameQuality
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        self.qualityLevel_field = min(maximum, self.qualityLevel_field)
        self.sampler.reset()
        self.lastScene = FrameQuality.NONE
        self.reportedStable = False
        LogUtil.getInstance().putF(unicode(StringMaker().append(self.tag).append(self.QUALITY).append(FrameQuality.name(self.qualityLevel_field)).append(self.CACHED).appendboolean(self.saved == self.qualityLevel_field)), self, self.START_METHOD)
    

    def samplingDemo(self):
        from ab.org.allbinary.graphics.opengles.FrameQuality import FrameQuality
        from ab.org.allbinary.graphics.opengles.FrameQuality import FrameQuality
        from ab.org.allbinary.graphics.opengles.FrameQuality import FrameQuality
        if self.source.scene() == FrameQuality.DEMO:
            return True
        if self.lastScene != FrameQuality.NONE:
            self.lastScene = FrameQuality.NONE
            self.sampler.reset()
            self.reportedStable = False
        return False
    

    @java_hints(now="long", drewScene="bool", canRestartDemo="bool")
    def measure(self, now, drewScene, canRestartDemo):
        from ab.org.allbinary.graphics.opengles.FrameQuality import FrameQuality
        from ab.org.allbinary.graphics.opengles.FrameQuality import FrameQuality
        from ab.org.allbinary.graphics.opengles.FrameQuality import FrameQuality
        from ab.org.allbinary.graphics.opengles.FrameQuality import FrameQuality
        from ab.org.allbinary.graphics.opengles.FrameQuality import FrameQuality
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        if self.legacy() or self.pendingLegacy:
            return False
        scene = (self.source.scene() if drewScene else FrameQuality.NONE)
        if scene != self.lastScene:
            self.lastScene = scene
            self.reportedStable = False
            self.sampler.reset()
        if scene != FrameQuality.DEMO:
            return False
        target = self.source.targetMs()
        result = self.sampler.sample(now, scene, target, self.qualityLevel_field)
        if result < 0:
            return False
        stable = result == self.qualityLevel_field
        if stable and self.reportedStable:
            return False
        self.reportedStable = stable
        self.pendingLegacy = result == FrameQuality.LEGACY and not (canRestartDemo)
        LogUtil.getInstance().putF(unicode(StringMaker().append(self.tag).append(self.MEASURED).append(FrameQuality.name(self.qualityLevel_field)).append(self.SCENE).append(self.DEMO).append(self.AVERAGE_MS).appendint(int(self.sampler.averageMs())).append(self.TARGET_MS).appendint(target).append(self.LATE_PERCENT).appendint(int(self.sampler.latePercent())).append(self.QUALITY).append(FrameQuality.name(result)).append(self.STABLE).appendboolean(stable).append(self.NEXT_LAUNCH).appendboolean(self.pendingLegacy)), self, self.MEASURE_METHOD)
        if result != self.saved:
            self.save(result)
            self.saved = result
        if stable or self.pendingLegacy:
            return False
        self.qualityLevel_field = result
        return True
    

    @staticmethod
    @java_hints(size="int", level="int")
    def scaledSize(size, level):
        from ab.org.allbinary.graphics.opengles.FrameQuality import FrameQuality
        from ab.org.allbinary.graphics.opengles.FrameQuality import FrameQuality
        from ab.org.allbinary.graphics.opengles.FrameQuality import FrameQuality
        if level == FrameQuality.LOW or level == FrameQuality.MEDIUM:
            return max(1, java_idiv((_jw if [_jw for _jw in (size * ((3 if level == FrameQuality.MEDIUM else 2)),)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000), 4))
        return size
# from org.allbinary.logic.string.StringMaker import StringMaker
# from org.allbinary.logic.communication.log.LogUtil import LogUtil
from ab.org.allbinary.graphics.opengles.FrameQuality import FrameQuality


