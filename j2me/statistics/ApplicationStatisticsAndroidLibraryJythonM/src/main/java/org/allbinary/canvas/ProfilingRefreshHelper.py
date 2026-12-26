# -*- coding: utf-8 -*-
#
# AllBinary Open License Version 1
# Copyright (c) 2011 AllBinary
# 
# By agreeing to this license you and any business entity you represent are
# legally bound to the AllBinary Open License Version 1 legal agreement.
# 
# You may obtain the AllBinary Open License Version 1 legal agreement from
# AllBinary or the root directory of AllBinary's AllBinary Platform repository.
# 
# Created By: Travis Berthelot
#  
# Generated Code Do Not Modify
# package org.allbinary.canvas

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

import time
from ab.java.lang.JavaRuntimeStatic import java_super_call
from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import java_substring, java_last_index_of, java_split, java_get_bytes, java_new_string, java_int_to_string
from ab.java.lang.JavaRuntimeStatic import lazy_static
from ab.org.allbinary.canvas.AndroidGameStatistics import AndroidGameStatistics


@java_inherited_overloads
class ProfilingRefreshHelper(AndroidGameStatistics):
    instance = None
    def _java_defaults(self):
        vars(self).setdefault("firstTime", False)
        vars(self).setdefault("bestFrameProcessingTime", 0)
        vars(self).setdefault("worstFrameProcessingTime", 0)
        vars(self).setdefault("frameProcessingTimeElapsed", 0)

    def _init_fields(self):
        self.firstTime = True
        if "bestFrameProcessingTime" not in vars(self): self.bestFrameProcessingTime = 0
        if "worstFrameProcessingTime" not in vars(self): self.worstFrameProcessingTime = 0
        if "frameProcessingTimeElapsed" not in vars(self): self.frameProcessingTimeElapsed = 0
    

    @staticmethod
    def getInstance():
        return ProfilingRefreshHelper.instance
    

    def __init__(self):
        ProfilingRefreshHelper._java_defaults(self)
        super(ProfilingRefreshHelper, self).__init__()
        ProfilingRefreshHelper._init_fields(self)
    

    @java_hints(view="View")
    def initView(self, view):
        from ab.android.view.View import View
        java_super_call(super(ProfilingRefreshHelper, self), "initView", view)
        self.frameProcessingTimeElapsed = self.getTimeDelayHelper().getStartTime()
        self.bestFrameProcessingTime = 2147483647
        self.worstFrameProcessingTime = 0
    

    def nextFrame(self):
        self.frameProcessingTimeElapsed = int(time.time() * 1000) - self.frameProcessingTimeElapsed
        if self.firstTime != True:
            if self.frameProcessingTimeElapsed > self.worstFrameProcessingTime:
                self.worstFrameProcessingTime = (_jw if [_jw for _jw in (self.frameProcessingTimeElapsed,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000)
            if self.frameProcessingTimeElapsed < self.bestFrameProcessingTime:
                self.bestFrameProcessingTime = (_jw if [_jw for _jw in (self.frameProcessingTimeElapsed,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000)
        else:
            self.firstTime = False
        java_super_call(super(ProfilingRefreshHelper, self), "nextFrame")
    

    def toString(self):
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        return unicode(StringMaker().append(java_super_call(super(ProfilingRefreshHelper, self), "toString")).append(" Worst: ").appendint(self.worstFrameProcessingTime).append(" Best: ").appendint(self.bestFrameProcessingTime))

    def __str__(self):
        return self.toString()
# from android.view.View import View
# from org.allbinary.logic.string.StringMaker import StringMaker


def _ProfilingRefreshHelper_instance():
    return ProfilingRefreshHelper()

lazy_static(ProfilingRefreshHelper, "instance", _ProfilingRefreshHelper_instance)

