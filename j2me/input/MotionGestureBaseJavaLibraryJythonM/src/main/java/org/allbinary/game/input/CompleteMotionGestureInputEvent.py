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
# package org.allbinary.game.input

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import java_bases
from ab.org.allbinary.logic.util.event.AllBinaryEventObject import AllBinaryEventObject
from ab.org.allbinary.game.input.CompleteMotionGestureInputInterface import CompleteMotionGestureInputInterface


@java_inherited_overloads
class CompleteMotionGestureInputEvent(object):
    __metaclass__ = __import__("ab.java.lang.JavaRuntimeStatic", fromlist=["java_class_with_bases"]).java_class_with_bases(java_bases(AllBinaryEventObject, CompleteMotionGestureInputInterface))
    def _java_defaults(self):
        vars(self).setdefault("logUtil", None)
        vars(self).setdefault("name", None)
        vars(self).setdefault("motionGestureInput", None)

    def _init_fields(self):
        from ab.org.allbinary.input.motion.gesture.TouchMotionGestureFactory import TouchMotionGestureFactory
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        from ab.org.allbinary.logic.string.StringUtil import StringUtil
        self.logUtil = LogUtil.getInstance()
        self.name = StringUtil.getInstance().EMPTY_STRING
        self.motionGestureInput = TouchMotionGestureFactory.getInstance().NO_MOTION
    

    @java_hints(name="str", motionGestureInput="MotionGestureInput")
    def __init__(self, name, motionGestureInput):
        CompleteMotionGestureInputEvent._java_defaults(self)
        from ab.org.allbinary.input.motion.gesture.MotionGestureInput import MotionGestureInput
        from ab.org.allbinary.string.CommonStrings import CommonStrings
        super(CompleteMotionGestureInputEvent, self).__init__(motionGestureInput)
        CompleteMotionGestureInputEvent._init_fields(self)
        self.setName(name)
        try:
            self.setMotionGestureInput(motionGestureInput)
        except (Exception, __import__('java.lang', fromlist=['Exception']).Exception) as e:
            commonStrings = CommonStrings.getInstance()
            self.logUtil.put(commonStrings.EXCEPTION, self, "InputToGameKeyEventAction", e)
    

    @java_hints(name="str")
    def setName(self, name):
        self.name = name
    

    def getName(self):
        return self.name
    

    @java_hints(motionGestureInput="MotionGestureInput")
    def setMotionGestureInput(self, motionGestureInput):
        from ab.org.allbinary.input.motion.gesture.MotionGestureInput import MotionGestureInput
        self.motionGestureInput = motionGestureInput
    

    def getMotionGestureInput(self):
        from ab.org.allbinary.input.motion.gesture.MotionGestureInput import MotionGestureInput
        return self.motionGestureInput
# from org.allbinary.input.motion.gesture.MotionGestureInput import MotionGestureInput
# from org.allbinary.input.motion.gesture.TouchMotionGestureFactory import TouchMotionGestureFactory
# from org.allbinary.logic.communication.log.LogUtil import LogUtil
# from org.allbinary.logic.string.StringUtil import StringUtil
# from org.allbinary.string.CommonStrings import CommonStrings


