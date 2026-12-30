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
# package org.allbinary.input.motion.button

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_predicate
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import java_substring, java_last_index_of, java_split, java_get_bytes, java_new_string, java_int_to_string
from ab.java.lang.JavaRuntimeStatic import lazy_static


class TouchScreenFactory(object):
    SINGLETON = None

    def _init_fields(self):
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        self.logUtil = LogUtil.getInstance()
        if "touch" not in vars(self): self.touch = False
        if "multiTouch" not in vars(self): self.multiTouch = False
        if "multiTouchDistinct" not in vars(self): self.multiTouchDistinct = False
        self.touchScreenType = TouchScreenTypesFactory.getInstance().NOTOUCH
    

    def __init__(self):
        from ab.org.allbinary.string.CommonStrings import CommonStrings
        TouchScreenFactory._init_fields(self)
        try:
            self.setTouch(True)
            self.setMultiTouch(False)
        except (Exception, __import__('java.lang', fromlist=['Exception']).Exception) as e:
            commonStrings = CommonStrings.getInstance()
            self.logUtil.put(commonStrings.EXCEPTION, TouchScreenFactory.SINGLETON, commonStrings.GET_INSTANCE, e)
    

    @staticmethod
    def getInstance():
        return TouchScreenFactory.SINGLETON
    

    @java_hints(multiTouch="bool")
    def setMultiTouch(self, multiTouch):
        self.multiTouch = multiTouch
    

    def isMultiTouch(self):
        return self.multiTouch
    

    @java_hints(touch="bool")
    def setTouch(self, touch):
        self.touch = touch
    

    def isTouch(self):
        return self.touch
    

    @java_hints(multiTouchDistinct="bool")
    def setMultiTouchDistinct(self, multiTouchDistinct):
        self.multiTouchDistinct = multiTouchDistinct
    

    def isMultiTouchDistinct(self):
        return self.multiTouchDistinct
    

    @java_hints(touchScreenType="TouchScreenType")
    def setTouchScreenType(self, touchScreenType):
        self.touchScreenType = touchScreenType
    

    def getTouchScreenType(self):
        return self.touchScreenType
    

    def toString(self):
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        from ab.org.allbinary.logic.string.StringUtil import StringUtil
        stringBuffer = StringMaker()
        stringBuffer.append("TouchScreen: ")
        stringBuffer.appendboolean(java_predicate(self, "isTouch"))
        stringBuffer.append(" MultiTouch: ")
        stringBuffer.appendboolean(java_predicate(self, "isMultiTouch"))
        stringBuffer.append(" Distinct MultiTouch: ")
        stringBuffer.appendboolean(java_predicate(self, "isMultiTouchDistinct"))
        stringBuffer.append(" TouchScreenType: ")
        stringBuffer.append(StringUtil.getInstance().toString(self.getTouchScreenType()))
        return unicode(stringBuffer)

    def __str__(self):
        return self.toString()
# from org.allbinary.logic.communication.log.LogUtil import LogUtil
# from org.allbinary.logic.string.StringMaker import StringMaker
# from org.allbinary.logic.string.StringUtil import StringUtil
# from org.allbinary.string.CommonStrings import CommonStrings
from ab.org.allbinary.input.motion.button.TouchScreenTypesFactory import TouchScreenTypesFactory


def _TouchScreenFactory_SINGLETON():
    return TouchScreenFactory()

lazy_static(TouchScreenFactory, "SINGLETON", _TouchScreenFactory_SINGLETON)

