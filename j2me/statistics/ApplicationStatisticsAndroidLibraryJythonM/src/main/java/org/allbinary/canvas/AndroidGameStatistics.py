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

from ab.java.lang.JavaRuntimeStatic import java_super_call
from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_divide
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import java_substring, java_last_index_of, java_split, java_get_bytes, java_new_string, java_int_to_string
from ab.org.allbinary.canvas.BaseGameStatistics import BaseGameStatistics


@java_inherited_overloads
class AndroidGameStatistics(BaseGameStatistics):
    def _java_defaults(self):
        vars(self).setdefault("view", None)
        vars(self).setdefault("totalOnDraws", 0)
        vars(self).setdefault("ANDROID_STRING_ARRAY", None)
        vars(self).setdefault("TOTAL_ONDRAWS", None)
        vars(self).setdefault("ONDRAWS_RATE", None)

    def _init_fields(self):
        from ab.org.allbinary.android.view.BaseViewWrapper import BaseViewWrapper
        self.view = BaseViewWrapper.NULL_VIEW_WRAPPER
        if "totalOnDraws" not in vars(self): self.totalOnDraws = 0
        self.ANDROID_STRING_ARRAY = [None] * (14)
        self.TOTAL_ONDRAWS = " Total onDraws: "
        self.ONDRAWS_RATE = " onDraws(/10) Sec: "
    

    def __init__(self):
        AndroidGameStatistics._java_defaults(self)
        from ab.org.allbinary.logic.string.StringUtil import StringUtil
        super(AndroidGameStatistics, self).__init__()
        AndroidGameStatistics._init_fields(self)
        stringUtil = StringUtil.getInstance()
        for index in range(0, len(self.ANDROID_STRING_ARRAY)):
            self.ANDROID_STRING_ARRAY[index] = stringUtil.EMPTY_STRING
    

    @java_hints(view="View")
    def initView(self, view):
        from ab.android.view.View import View
        from ab.org.allbinary.android.view.ViewWrapper import ViewWrapper
        java_super_call(super(AndroidGameStatistics, self), "init")
        self.view = ViewWrapper(view)
        self.totalOnDraws = 0
    

    def process(self):
        self.view.postInvalidate()
    

    def nextOnDraw(self):
        self.totalOnDraws = self.totalOnDraws + 1 if self.totalOnDraws != 9223372036854775807 else -9223372036854775808
    

    def toStringArray(self):
        stringArray = java_super_call(super(AndroidGameStatistics, self), "toStringArray")
        for index in range(0, len(stringArray)):
            self.ANDROID_STRING_ARRAY[index] = stringArray[index]
        totalTime = self.getTimeDelayHelper().getElapsed(self.gameTickTimeDelayHelper.startTime)
        totalTime = (java_ldiv(totalTime, 10000))
        self.ANDROID_STRING_ARRAY[10] = self.TOTAL_ONDRAWS
        self.ANDROID_STRING_ARRAY.__setitem__(11, unicode(self.totalOnDraws))
        self.ANDROID_STRING_ARRAY[12] = self.ONDRAWS_RATE
        self.ANDROID_STRING_ARRAY.__setitem__(13, unicode(java_ldiv(self.totalOnDraws, totalTime)))
        return self.ANDROID_STRING_ARRAY
    

    def toString(self):
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        totalTime = self.getTimeDelayHelper().getElapsed(self.gameTickTimeDelayHelper.startTime)
        totalTime = (java_ldiv(totalTime, 1000))
        if totalTime > 0:
            stringBuffer = StringMaker()
            stringBuffer.append(java_super_call(super(AndroidGameStatistics, self), "toStringAt", totalTime))
            if self.totalOnDraws > 0:
                stringBuffer.append(self.TOTAL_ONDRAWS)
                stringBuffer.append(unicode(self.totalOnDraws))
                stringBuffer.append(self.ONDRAWS_RATE)
                drawsOverTime = unicode(java_ldiv(self.totalOnDraws, totalTime))
                stringBuffer.append(drawsOverTime)
            return unicode(stringBuffer)
        else:
            return self.NOT

    def __str__(self):
        return self.toString()
# from android.view.View import View
# from org.allbinary.android.view.BaseViewWrapper import BaseViewWrapper
# from org.allbinary.android.view.ViewWrapper import ViewWrapper
# from org.allbinary.logic.string.StringMaker import StringMaker
# from org.allbinary.logic.string.StringUtil import StringUtil


