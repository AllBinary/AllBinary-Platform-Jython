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
from ab.java.lang.JavaRuntimeStatic import lazy_static


class TouchScreenTypeFactory(object):
    instance = None
    

    @staticmethod
    def getInstance():
        return TouchScreenTypeFactory.instance
    

    @java_hints(activity="Activity")
    def update(self, activity):
        from ab.org.allbinary.input.motion.button.TouchScreenFactory import TouchScreenFactory
        from ab.org.allbinary.input.motion.button.TouchScreenTypesFactory import TouchScreenTypesFactory
        from ab.android.app.Activity import Activity
        from ab.android.content.res.Configuration import Configuration
        from ab.org.allbinary.string.CommonStrings import CommonStrings
        from ab.org.allbinary.logic.communication.log.PreLogUtil import PreLogUtil
        commonStrings = CommonStrings.getInstance()
        touchScreenFactory = TouchScreenFactory.getInstance()
        touchScreenTypesFactory = TouchScreenTypesFactory.getInstance()
        configuration = activity.getResources().getConfiguration()
        touchScreen = configuration.touchscreen
        if touchScreen == Configuration.TOUCHSCREEN_FINGER:
            touchScreenFactory.setTouchScreenType(touchScreenTypesFactory.FINGER)
            if not (java_predicate(touchScreenFactory, "isTouch")):
                PreLogUtil.put("Not Really Exception: This indicates that a touch screen does exist but is not API8 so we will try it", self, commonStrings.PROCESS)
                touchScreenFactory.setTouch(True)
        elif touchScreen == Configuration.TOUCHSCREEN_STYLUS:
            touchScreenFactory.setTouchScreenType(touchScreenTypesFactory.STYLUS)
            if not (java_predicate(touchScreenFactory, "isTouch")):
                PreLogUtil.put("Not Really Exception: This indicates that a touch screen does exist but is not API8 so we will try it", self, commonStrings.PROCESS)
                touchScreenFactory.setTouch(True)
        elif touchScreen == Configuration.TOUCHSCREEN_NOTOUCH:
            touchScreenFactory.setTouchScreenType(touchScreenTypesFactory.NOTOUCH)
        elif touchScreen == Configuration.TOUCHSCREEN_UNDEFINED:
            touchScreenFactory.setTouchScreenType(touchScreenTypesFactory.UNDEFINED)
# from android.app.Activity import Activity
# from android.content.res.Configuration import Configuration
# from org.allbinary.string.CommonStrings import CommonStrings
# from org.allbinary.logic.communication.log.PreLogUtil import PreLogUtil


def _TouchScreenTypeFactory_instance():
    return TouchScreenTypeFactory()

lazy_static(TouchScreenTypeFactory, "instance", _TouchScreenTypeFactory_instance)

