# -*- coding: utf-8 -*-
#
# AllBinary Open License Version 1
# Copyright (c) 2009 AllBinary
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
# package org.allbinary.android.input.motion

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import lazy_static
from ab.org.allbinary.android.input.motion.MotionEventProcessor import MotionEventProcessor


@java_inherited_overloads
class TrackballGameInputMotionEventProcessor(MotionEventProcessor):
    PROCESSOR = None
    def _java_defaults(self):
        vars(self).setdefault("logUtil", None)
        vars(self).setdefault("listener", None)
        vars(self).setdefault("commonStrings", None)

    def _init_fields(self):
        from ab.org.allbinary.game.input.motion.action.SingleKeyPressGameKeyFromMotionGestureEventListener import SingleKeyPressGameKeyFromMotionGestureEventListener
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        from ab.org.allbinary.string.CommonStrings import CommonStrings
        self.logUtil = LogUtil.getInstance()
        self.listener = SingleKeyPressGameKeyFromMotionGestureEventListener()
        self.commonStrings = CommonStrings.getInstance()
    

    @staticmethod
    def getInstance():
        return TrackballGameInputMotionEventProcessor.PROCESSOR
    

    def __init__(self):
        TrackballGameInputMotionEventProcessor._java_defaults(self)
        super(TrackballGameInputMotionEventProcessor, self).__init__()
        TrackballGameInputMotionEventProcessor._init_fields(self)
    

    @java_hints(motionEvent="MotionEvent")
    def process(self, motionEvent):
        from ab.android.view.MotionEvent import MotionEvent
        from ab.org.allbinary.input.motion.trackball.action.DownTrackballInputToGameKeyEventAction import DownTrackballInputToGameKeyEventAction
        from ab.org.allbinary.input.motion.trackball.action.LeftTrackballInputToGameKeyEventAction import LeftTrackballInputToGameKeyEventAction
        from ab.org.allbinary.input.motion.trackball.action.RightTrackballInputToGameKeyEventAction import RightTrackballInputToGameKeyEventAction
        from ab.org.allbinary.input.motion.trackball.action.UpTrackballInputToGameKeyEventAction import UpTrackballInputToGameKeyEventAction
        try:
            x = motionEvent.getX()
            y = motionEvent.getY()
            if x < 0.0:
                self.listener.onCompleteMotionGestureInputEvent(LeftTrackballInputToGameKeyEventAction.getInstance())
            elif x > 0.0:
                self.listener.onCompleteMotionGestureInputEvent(RightTrackballInputToGameKeyEventAction.getInstance())
            if y < 0.0:
                self.listener.onCompleteMotionGestureInputEvent(UpTrackballInputToGameKeyEventAction.getInstance())
            elif y > 0.0:
                self.listener.onCompleteMotionGestureInputEvent(DownTrackballInputToGameKeyEventAction.getInstance())
        except Exception as e:
            self.logUtil.put(self.commonStrings.EXCEPTION, self, self.commonStrings.PROCESS, e)
# from android.view.MotionEvent import MotionEvent
# from org.allbinary.game.input.motion.action.SingleKeyPressGameKeyFromMotionGestureEventListener import SingleKeyPressGameKeyFromMotionGestureEventListener
# from org.allbinary.input.motion.trackball.action.DownTrackballInputToGameKeyEventAction import DownTrackballInputToGameKeyEventAction
# from org.allbinary.input.motion.trackball.action.LeftTrackballInputToGameKeyEventAction import LeftTrackballInputToGameKeyEventAction
# from org.allbinary.input.motion.trackball.action.RightTrackballInputToGameKeyEventAction import RightTrackballInputToGameKeyEventAction
# from org.allbinary.input.motion.trackball.action.UpTrackballInputToGameKeyEventAction import UpTrackballInputToGameKeyEventAction
# from org.allbinary.logic.communication.log.LogUtil import LogUtil
# from org.allbinary.string.CommonStrings import CommonStrings


def _TrackballGameInputMotionEventProcessor_PROCESSOR():
    return TrackballGameInputMotionEventProcessor()

lazy_static(TrackballGameInputMotionEventProcessor, "PROCESSOR", _TrackballGameInputMotionEventProcessor_PROCESSOR)

