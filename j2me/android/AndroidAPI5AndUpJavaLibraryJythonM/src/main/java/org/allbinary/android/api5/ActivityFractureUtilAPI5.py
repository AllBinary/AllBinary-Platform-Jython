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
# package org.allbinary.android.api5

from __future__ import absolute_import, division, print_function, unicode_literals

from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import lazy_static
from ab.org.allbinary.android.api1.ActivityFractureUtilAPI1 import ActivityFractureUtilAPI1


@java_inherited_overloads
class ActivityFractureUtilAPI5(ActivityFractureUtilAPI1):
    instance5 = None
    def _java_defaults(self):
        vars(self).setdefault("FEATURE_TOUCHSCREEN_MULTITOUCH", None)
        vars(self).setdefault("FEATURE_TOUCHSCREEN", None)
        vars(self).setdefault("FEATURE_TOUCHSCREEN_MULTITOUCH_DISTINCT", None)

    def _init_fields(self):
        self.FEATURE_TOUCHSCREEN_MULTITOUCH = "android.hardware.touchscreen.multitouch"
        self.FEATURE_TOUCHSCREEN = "android.hardware.touchscreen"
        self.FEATURE_TOUCHSCREEN_MULTITOUCH_DISTINCT = "android.hardware.touchscreen.multitouch.distinct"

    def __init__(self):
        ActivityFractureUtilAPI5._java_defaults(self)
        super(ActivityFractureUtilAPI5, self).__init__()
        ActivityFractureUtilAPI5._init_fields(self)
    

    @staticmethod
    def getInstance():
        return ActivityFractureUtilAPI5.instance5
    

    def process(self, activity):
        from ab.android.app.Activity import Activity
        from ab.org.allbinary.input.motion.button.TouchScreenTypeFactory import TouchScreenTypeFactory
        from ab.org.allbinary.string.CommonStrings import CommonStrings
        from ab.org.allbinary.logic.communication.log.PreLogUtil import PreLogUtil
        from ab.org.allbinary.input.motion.button.TouchScreenFactory import TouchScreenFactory
        touchScreenFactory = TouchScreenFactory.getInstance()
        touchScreenTypeFactory = TouchScreenTypeFactory.getInstance()
        touchScreenFactory.setTouch(self.isTouch(activity))
        touchScreenFactory.setMultiTouch(self.isMultiTouch(activity))
        touchScreenFactory.setMultiTouchDistinct(self.isMultiTouchDistinct(activity))
        touchScreenTypeFactory.update(activity)
        commonStrings = CommonStrings.getInstance()
        PreLogUtil.put(unicode(touchScreenFactory), self, commonStrings.PROCESS)
    

    def isTouch(self, activity):
        from ab.android.app.Activity import Activity
        return self.isFeature(activity, self.FEATURE_TOUCHSCREEN)
    

    def isMultiTouch(self, activity):
        from ab.android.app.Activity import Activity
        return self.isFeature(activity, self.FEATURE_TOUCHSCREEN_MULTITOUCH)
    

    def isMultiTouchDistinct(self, activity):
        from ab.android.app.Activity import Activity
        return self.isFeature(activity, self.FEATURE_TOUCHSCREEN_MULTITOUCH_DISTINCT)
    

    def isFeature(self, activity, property):
        from ab.android.app.Activity import Activity
        return activity.getPackageManager().hasSystemFeature(property)
# from android.app.Activity import Activity
# from org.allbinary.input.motion.button.TouchScreenTypeFactory import TouchScreenTypeFactory
# from org.allbinary.string.CommonStrings import CommonStrings
# from org.allbinary.logic.communication.log.PreLogUtil import PreLogUtil
# from org.allbinary.input.motion.button.TouchScreenFactory import TouchScreenFactory


def _ActivityFractureUtilAPI5_instance5():
    return ActivityFractureUtilAPI5()

lazy_static(ActivityFractureUtilAPI5, "instance5", _ActivityFractureUtilAPI5_instance5)

