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
    

    def __init__(self, signed):
        GameMotionGestureListener._init_fields(self)
        self.logUtil.putF(self.commonStrings.START, self, self.commonStrings.CONSTRUCTOR)
        self.signed = signed
    

    def onEvent(self, eventObject):
        from ab.org.allbinary.logic.communication.log.ForcedLogUtil import ForcedLogUtil
        from ab.org.allbinary.logic.util.event.AllBinaryEventObject import AllBinaryEventObject
        ForcedLogUtil.log(self.commonStrings.NOT_IMPLEMENTED, self)
    

    def onUpMotionGestureEvent(self, ev):
        self.onMotionGestureEvent(ev)
    

    def onDownMotionGestureEvent(self, ev):
        self.onMotionGestureEvent(ev)
    

    def onLeftMotionGestureEvent(self, ev):
        self.onMotionGestureEvent(ev)
    

    def onRightMotionGestureEvent(self, ev):
        self.onMotionGestureEvent(ev)
    

    def onDiagonalDownRightMotionGestureEvent(self, ev):
        self.onMotionGestureEvent(ev)
    

    def onDiagonalDownLeftMotionGestureEvent(self, ev):
        self.onMotionGestureEvent(ev)
    

    def onDiagonalUpRightMotionGestureEvent(self, ev):
        self.onMotionGestureEvent(ev)
    

    def onDiagonalUpLeftMotionGestureEvent(self, ev):
        self.onMotionGestureEvent(ev)
    

    def onPressedMotionGestureEvent(self, ev):
        self.touchGestureCollection.add(ev.getMotionGesture())
    

    def released(self, ev):
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        from ab.org.allbinary.logic.string.StringUtil import StringUtil
        try:
            self.touchGestureCollection.add(ev.getMotionGesture())
            self.signed.onMotionGestureCompleted(self.touchGestureCollection)
            self.touchGestureCollection.clear()
        except Exception as e:
            stringBuffer = StringMaker()
            stringBuffer.append(self.commonStrings.EXCEPTION_LABEL)
            stringBuffer.append(StringUtil.getInstance().toString(ev.getMotionGesture()))
            self.logUtil.put(unicode(stringBuffer), self, "release", e)
    

    def onScrolledMotionGestureEvent(self, motionGestureEvent):
        pass
    

    def onMotionGestureEvent(self, ev):
        from ab.org.allbinary.input.motion.gesture.MotionGestureInput import MotionGestureInput
        from ab.org.allbinary.input.motion.gesture.TouchMotionGestureFactory import TouchMotionGestureFactory
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        from ab.org.allbinary.logic.string.StringUtil import StringUtil
        try:
            motionGestureInput = ev.getMotionGesture()
            if motionGestureInput == TouchMotionGestureFactory.getInstance().PRESSED:
                self.onPressedMotionGestureEvent(ev)
            elif motionGestureInput == TouchMotionGestureFactory.getInstance().RELEASED:
                self.released(ev)
            else:
                self.motionGestureCollection.add(motionGestureInput)
                self.signed.onMotionGestureCompleted(self.motionGestureCollection)
                self.motionGestureCollection.clear()
                self.touchGestureCollection.clear()
        except Exception as e:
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


