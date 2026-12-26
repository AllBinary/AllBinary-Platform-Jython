# -*- coding: utf-8 -*-
# Generated Code Do Not Modify
# package org.allbinary.graphics.opengles

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

import math
from ab.java.lang.JavaRuntimeStatic import java_divide
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import java_fmax, java_fmin


# Sample only consecutive frames from the same driving scene. Times are monotonic milliseconds. 
class FrameQuality(object):
    LEGACY = 0
    LOW = 1
    MEDIUM = 2
    HIGH = 3
    ULTRA = 4
    NONE = 0
    DEMO = 1
    GAME_START = 2
    NAMES = ["Legacy", "Low", "Medium", "High", "Ultra"]
    WINDOW_MS = 3000
    CLOCK_TOLERANCE_MS = 1
    LATE_LIMIT_PERCENT = 20

    def _init_fields(self):
        if "scene" not in vars(self): self.scene = 0
        if "previous" not in vars(self): self.previous = 0
        if "readyAt" not in vars(self): self.readyAt = 0
        if "elapsed" not in vars(self): self.elapsed = 0
        if "count" not in vars(self): self.count = 0
        if "late" not in vars(self): self.late = 0
        if "slowWindows" not in vars(self): self.slowWindows = 0
        if "averageMs_field" not in vars(self): self.averageMs_field = 0
        if "latePercent_field" not in vars(self): self.latePercent_field = 0

    def __init__(self):
        FrameQuality._init_fields(self)
    

    def averageMs(self):
        return self.averageMs_field
    

    def latePercent(self):
        return self.latePercent_field
    

    @staticmethod
    @java_hints(level="int")
    def name(level):
        return FrameQuality.NAMES[level]
    

    def reset(self):
        self.scene = FrameQuality.NONE
        self.slowWindows = 0
    

    @java_hints(now="long", currentScene="int", targetMs="int", level="int")
    def sample(self, now, currentScene, targetMs, level):
        delta = (_jw if [_jw for _jw in (now - self.previous,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x8000000000000000) & 0xFFFFFFFFFFFFFFFF) - 0x8000000000000000)
        self.previous = now
        if currentScene != FrameQuality.DEMO or currentScene != self.scene or delta <= 0 or delta > 500:
            self.scene = currentScene
            self.readyAt = (_jw if [_jw for _jw in (now + FrameQuality.WINDOW_MS,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x8000000000000000) & 0xFFFFFFFFFFFFFFFF) - 0x8000000000000000)
            self.elapsed = 0
            self.count = 0
            self.late = 0
            self.slowWindows = 0
            return -1
        if now < self.readyAt:
            return -1
        self.elapsed = (_jw if [_jw for _jw in (self.elapsed + delta,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x8000000000000000) & 0xFFFFFFFFFFFFFFFF) - 0x8000000000000000)
        self.count = self.count + 1 if self.count != 2147483647 else -2147483648
        if delta > (_jw if [_jw for _jw in (targetMs + FrameQuality.CLOCK_TOLERANCE_MS,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000):
            self.late = self.late + 1 if self.late != 2147483647 else -2147483648
        if self.elapsed < FrameQuality.WINDOW_MS:
            return -1
        self.averageMs_field = (_jw if [_jw for _jw in ((java_ldiv(((_jw if [_jw for _jw in (self.elapsed + java_idiv(self.count, 2),)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x8000000000000000) & 0xFFFFFFFFFFFFFFFF) - 0x8000000000000000)), self.count)),)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000)
        self.latePercent_field = java_idiv((_jw if [_jw for _jw in (self.late * 100,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000), self.count)
        slow = self.latePercent_field >= FrameQuality.LATE_LIMIT_PERCENT or (self.latePercent_field >= 10 and self.averageMs_field > (_jw if [_jw for _jw in (targetMs + FrameQuality.CLOCK_TOLERANCE_MS,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000))
        self.elapsed = 0
        self.count = 0
        self.late = 0
        if not (slow):
            self.slowWindows = 0
            return level
        self.slowWindows = self.slowWindows + 1 if self.slowWindows != 2147483647 else -2147483648
        if self.slowWindows < 2 and self.averageMs_field < java_idiv((_jw if [_jw for _jw in (targetMs * 3,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000), 2):
            return -1
        self.slowWindows = 0
        self.readyAt = (_jw if [_jw for _jw in (now + 750,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x8000000000000000) & 0xFFFFFFFFFFFFFFFF) - 0x8000000000000000)
        return max(FrameQuality.LEGACY, (_jw if [_jw for _jw in (level - 1,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000))


