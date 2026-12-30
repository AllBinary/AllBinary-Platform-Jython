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
# package org.allbinary.input.motion.gesture.observer

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import java_substring, java_last_index_of, java_split, java_get_bytes, java_new_string, java_int_to_string
from ab.org.allbinary.input.motion.gesture.observer.MotionGestureEventListener import MotionGestureEventListener


class GameMotionGestureListener(MotionGestureEventListener):

    def _init_fields(self):
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        from ab.org.allbinary.string.CommonStrings import CommonStrings
        from ab.org.allbinary.util.BasicArrayListD import BasicArrayListD
        self.logUtil = LogUtil.getInstance()
        self.commonStrings = CommonStrings.getInstance()
        self.motionGestureCollection = BasicArrayListD()
        self.touchGestureCollection = BasicArrayListD()
        if "signed" not in vars(self): self.signed = None
    

    @java_hints(signed="CompleteMotionGestureListenerInterface")
    def __init__(self, signed):
        GameMotionGestureListener._init_fields(self)
        self.logUtil.putF(self.commonStrings.START, self, self.commonStrings.CONSTRUCTOR)
        self.signed = signed
    

    @java_hints(eventObject="AllBinaryEventObject")
    def onEvent(self, eventObject):
        from ab.org.allbinary.logic.communication.log.ForcedLogUtil import ForcedLogUtil
        from ab.org.allbinary.logic.util.event.AllBinaryEventObject import AllBinaryEventObject
        ForcedLogUtil.log(self.commonStrings.NOT_IMPLEMENTED, self)
    

    @java_hints(ev="MotionGestureEvent")
    def onUpMotionGestureEvent(self, ev):
        self.onMotionGestureEvent(ev)
    

    @java_hints(ev="MotionGestureEvent")
    def onDownMotionGestureEvent(self, ev):
        self.onMotionGestureEvent(ev)
    

    @java_hints(ev="MotionGestureEvent")
    def onLeftMotionGestureEvent(self, ev):
        self.onMotionGestureEvent(ev)
    

    @java_hints(ev="MotionGestureEvent")
    def onRightMotionGestureEvent(self, ev):
        self.onMotionGestureEvent(ev)
    

    @java_hints(ev="MotionGestureEvent")
    def onDiagonalDownRightMotionGestureEvent(self, ev):
        self.onMotionGestureEvent(ev)
    

    @java_hints(ev="MotionGestureEvent")
    def onDiagonalDownLeftMotionGestureEvent(self, ev):
        self.onMotionGestureEvent(ev)
    

    @java_hints(ev="MotionGestureEvent")
    def onDiagonalUpRightMotionGestureEvent(self, ev):
        self.onMotionGestureEvent(ev)
    

    @java_hints(ev="MotionGestureEvent")
    def onDiagonalUpLeftMotionGestureEvent(self, ev):
        self.onMotionGestureEvent(ev)
    

    @java_hints(ev="MotionGestureEvent")
    def onPressedMotionGestureEvent(self, ev):
        self.touchGestureCollection.add(ev.getMotionGesture())
    

    @java_hints(ev="MotionGestureEvent")
    def released(self, ev):
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        from ab.org.allbinary.logic.string.StringUtil import StringUtil
        try:
            self.touchGestureCollection.add(ev.getMotionGesture())
            self.signed.onMotionGestureCompleted(self.touchGestureCollection)
            self.touchGestureCollection.clear()
        except (Exception, __import__('java.lang', fromlist=['Exception']).Exception) as e:
            stringBuffer = StringMaker()
            stringBuffer.append(self.commonStrings.EXCEPTION_LABEL)
            stringBuffer.append(StringUtil.getInstance().toString(ev.getMotionGesture()))
            self.logUtil.put(unicode(stringBuffer), self, "release", e)
    

    @java_hints(motionGestureEvent="MotionGestureEvent")
    def onScrolledMotionGestureEvent(self, motionGestureEvent):
        pass
    

    @java_hints(ev="MotionGestureEvent")
    def onMotionGestureEvent(self, ev):
        from ab.org.allbinary.input.motion.gesture.MotionGestureInput import MotionGestureInput
        from ab.org.allbinary.input.motion.gesture.TouchMotionGestureFactory import TouchMotionGestureFactory
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        from ab.org.allbinary.logic.string.StringUtil import StringUtil
        try:
            motionGestureInput = ev.getMotionGesture()
            if motionGestureInput is TouchMotionGestureFactory.getInstance().PRESSED:
                self.onPressedMotionGestureEvent(ev)
            elif motionGestureInput is TouchMotionGestureFactory.getInstance().RELEASED:
                self.released(ev)
            else:
                self.motionGestureCollection.add(motionGestureInput)
                self.signed.onMotionGestureCompleted(self.motionGestureCollection)
                self.motionGestureCollection.clear()
                self.touchGestureCollection.clear()
        except (Exception, __import__('java.lang', fromlist=['Exception']).Exception) as e:
            stringBuffer = StringMaker()
            stringBuffer.append(self.commonStrings.EXCEPTION_LABEL)
            stringBuffer.append(StringUtil.getInstance().toString(ev.getMotionGesture()))
            self.logUtil.put(unicode(stringBuffer), self, "onMotionGestureEvent", e)
# from org.allbinary.input.motion.gesture.MotionGestureInput import MotionGestureInput
# from org.allbinary.input.motion.gesture.TouchMotionGestureFactory import TouchMotionGestureFactory
# from org.allbinary.logic.communication.log.ForcedLogUtil import ForcedLogUtil
# from org.allbinary.logic.communication.log.LogUtil import LogUtil
# from org.allbinary.logic.string.StringMaker import StringMaker
# from org.allbinary.logic.string.StringUtil import StringUtil
# from org.allbinary.logic.util.event.AllBinaryEventObject import AllBinaryEventObject
# from org.allbinary.string.CommonStrings import CommonStrings
# from org.allbinary.util.BasicArrayList import BasicArrayList
# from org.allbinary.util.BasicArrayListD import BasicArrayListD


