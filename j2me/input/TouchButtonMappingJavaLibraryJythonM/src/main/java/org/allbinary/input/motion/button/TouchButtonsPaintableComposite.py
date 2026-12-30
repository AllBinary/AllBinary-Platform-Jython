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

from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_predicate
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import java_substring, java_last_index_of, java_split, java_get_bytes, java_new_string, java_int_to_string
from ab.java.lang.JavaRuntimeStatic import java_bases
from ab.org.allbinary.game.input.CompleteMotionGestureInputEventListenerInterface import CompleteMotionGestureInputEventListenerInterface
from ab.org.allbinary.graphics.paint.ProcessPaintable import ProcessPaintable


@java_inherited_overloads
class TouchButtonsPaintableComposite(object):
    __metaclass__ = __import__("ab.java.lang.JavaRuntimeStatic", fromlist=["java_class_with_bases"]).java_class_with_bases(java_bases(ProcessPaintable, CompleteMotionGestureInputEventListenerInterface))
    def _java_defaults(self):
        vars(self).setdefault("logUtil", None)
        vars(self).setdefault("commonStrings", None)
        vars(self).setdefault("inputMappingInterface", None)
        vars(self).setdefault("touchButtonsPaintable", None)
        vars(self).setdefault("timeHelper", None)
        vars(self).setdefault("released", False)
        vars(self).setdefault("METHOD_NAME", None)
        vars(self).setdefault("RELEASE", None)
        vars(self).setdefault("FAST_REPEAT", None)
        vars(self).setdefault("IGNORE", None)

    def _init_fields(self):
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        from ab.org.allbinary.string.CommonStrings import CommonStrings
        from ab.org.allbinary.time.TimeDelayHelper import TimeDelayHelper
        self.logUtil = LogUtil.getInstance()
        self.commonStrings = CommonStrings.getInstance()
        if "inputMappingInterface" not in vars(self): self.inputMappingInterface = None
        if "touchButtonsPaintable" not in vars(self): self.touchButtonsPaintable = None
        self.timeHelper = TimeDelayHelper(250)
        self.released = True
        self.METHOD_NAME = "onCompleteMotionGestureInputEvent"
        self.RELEASE = "Ignoring: MotionGestureInput Release"
        self.FAST_REPEAT = "Ignoring: MotionGestureInput Repeated To Quickly"
        self.IGNORE = "Ignoring: Until Released"
    

    @java_hints(inputMappingInterface="InputMappingInterface", basicColor="BasicColor")
    def __init__(self, inputMappingInterface, basicColor):
        TouchButtonsPaintableComposite._java_defaults(self)
        from ab.org.allbinary.input.motion.button.TouchButtonsMappingPaintable import TouchButtonsMappingPaintable
        from ab.org.allbinary.game.input.CompleteMotionGestureInputEventHandler import CompleteMotionGestureInputEventHandler
        from ab.org.allbinary.game.input.mapping.InputMappingInterface import InputMappingInterface
        from ab.org.allbinary.graphics.color.BasicColor import BasicColor
        super(TouchButtonsPaintableComposite, self).__init__()
        TouchButtonsPaintableComposite._init_fields(self)
        self.inputMappingInterface = inputMappingInterface
        CompleteMotionGestureInputEventHandler.getInstance().addListenerInterface(self)
        self.touchButtonsPaintable = TouchButtonsMappingPaintable(basicColor)
    

    @java_hints(eventObject="AllBinaryEventObject")
    def onEvent(self, eventObject):
        from ab.org.allbinary.logic.communication.log.ForcedLogUtil import ForcedLogUtil
        from ab.org.allbinary.logic.util.event.AllBinaryEventObject import AllBinaryEventObject
        from ab.org.allbinary.logic.util.event.EventStrings import EventStrings
        ForcedLogUtil.log(EventStrings.getInstance().PERFORMANCE_MESSAGE, self)
    

    @java_hints(completeMotionGestureInputEvent="CompleteMotionGestureInputEvent")
    def onCompleteMotionGestureInputEvent(self, completeMotionGestureInputEvent):
        from ab.org.allbinary.game.input.CompleteMotionGestureInputEvent import CompleteMotionGestureInputEvent
        from ab.org.allbinary.game.input.GameKey import GameKey
        from ab.org.allbinary.game.input.motion.action.GameKeyCompleteMotionGestureInputEvent import GameKeyCompleteMotionGestureInputEvent
        from ab.org.allbinary.input.motion.gesture.MotionGestureInput import MotionGestureInput
        from ab.org.allbinary.input.motion.gesture.TouchMotionGestureFactory import TouchMotionGestureFactory
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        from ab.org.allbinary.logic.string.StringUtil import StringUtil
        try:
            self.logUtil.putF(self.commonStrings.START, self, "onCompleteMotionGestureInputEvent")
            touchMotionGestureFactory = TouchMotionGestureFactory.getInstance()
            gameKeyCompleteMotionGestureInputEvent = completeMotionGestureInputEvent
            gameKey = gameKeyCompleteMotionGestureInputEvent.getGameKey()
            motionGestureInput = completeMotionGestureInputEvent.getMotionGestureInput()
            if motionGestureInput is touchMotionGestureFactory.RELEASED:
                self.logUtil.putF(self.RELEASE, self, self.METHOD_NAME)
                self.released = True
                return
            if motionGestureInput is TouchMotionGestureFactory.getInstance().NO_MOTION and not (java_predicate(self.timeHelper, "isTimeTNT")):
                self.logUtil.putF(self.FAST_REPEAT, self, self.METHOD_NAME)
                return
            if not (self.released):
                self.logUtil.putF(self.IGNORE, self, self.METHOD_NAME)
                return
            self.released = False
            self.logUtil.putF(unicode(StringMaker().append("GameKey: ").append(StringUtil.getInstance().toString(gameKey)).append(" MotionGestureInput: ").append(StringUtil.getInstance().toString(motionGestureInput))), self, self.METHOD_NAME)
            self.inputMappingInterface.processInputMapping(gameKey, motionGestureInput)
        except (Exception, __import__('java.lang', fromlist=['Exception']).Exception) as e:
            self.logUtil.put(self.commonStrings.EXCEPTION, self, self.METHOD_NAME, e)
    

    def process(self):
        from ab.org.allbinary.game.input.CompleteMotionGestureInputEventHandler import CompleteMotionGestureInputEventHandler
        CompleteMotionGestureInputEventHandler.getInstance().removeListener(self)
# from org.allbinary.game.input.CompleteMotionGestureInputEvent import CompleteMotionGestureInputEvent
# from org.allbinary.game.input.CompleteMotionGestureInputEventHandler import CompleteMotionGestureInputEventHandler
# from org.allbinary.game.input.GameKey import GameKey
# from org.allbinary.game.input.mapping.InputMappingInterface import InputMappingInterface
# from org.allbinary.game.input.motion.action.GameKeyCompleteMotionGestureInputEvent import GameKeyCompleteMotionGestureInputEvent
# from org.allbinary.graphics.color.BasicColor import BasicColor
# from org.allbinary.input.motion.gesture.MotionGestureInput import MotionGestureInput
# from org.allbinary.input.motion.gesture.TouchMotionGestureFactory import TouchMotionGestureFactory
# from org.allbinary.logic.communication.log.ForcedLogUtil import ForcedLogUtil
# from org.allbinary.logic.communication.log.LogUtil import LogUtil
# from org.allbinary.logic.string.StringMaker import StringMaker
# from org.allbinary.logic.string.StringUtil import StringUtil
# from org.allbinary.logic.util.event.AllBinaryEventObject import AllBinaryEventObject
# from org.allbinary.logic.util.event.EventStrings import EventStrings
# from org.allbinary.string.CommonStrings import CommonStrings
# from org.allbinary.time.TimeDelayHelper import TimeDelayHelper


