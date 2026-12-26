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
# package org.allbinary.android.input.motion.api1

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import lazy_static
from ab.org.allbinary.android.input.motion.BaseGameInputMotionEventProcessor import BaseGameInputMotionEventProcessor


@java_inherited_overloads
class GameInputMotionEventProcessorAPI1(BaseGameInputMotionEventProcessor):
    instance = None
    def _java_defaults(self):
        vars(self).setdefault("logUtil", None)
        vars(self).setdefault("motionRecognizer", None)

    def _init_fields(self):
        from ab.org.allbinary.input.motion.AllMotionRecognizer import AllMotionRecognizer
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        self.logUtil = LogUtil.getInstance()
        self.motionRecognizer = AllMotionRecognizer()
    

    @staticmethod
    def getInstance():
        from ab.org.allbinary.logic.NullUtil import NullUtil
        if GameInputMotionEventProcessorAPI1.instance is NullUtil.getInstance().NULL_OBJECT:
            GameInputMotionEventProcessorAPI1.instance = GameInputMotionEventProcessorAPI1()
        return GameInputMotionEventProcessorAPI1.instance
    

    def __init__(self):
        GameInputMotionEventProcessorAPI1._java_defaults(self)
        super(GameInputMotionEventProcessorAPI1, self).__init__()
        GameInputMotionEventProcessorAPI1._init_fields(self)
    

    @java_hints(motionEvent="MotionEvent")
    def process(self, motionEvent):
        from ab.android.view.MotionEvent import MotionEvent
        try:
            x = int(motionEvent.getX())
            y = int(motionEvent.getY())
            action = motionEvent.getAction()
            if action == MotionEvent.ACTION_DOWN:
                self.motionRecognizer.processStartMotionEvent(x, y, motionEvent.getDeviceId(), 0)
            elif action == MotionEvent.ACTION_UP or action == MotionEvent.ACTION_CANCEL:
                self.motionRecognizer.processEndMotionEvent(x, y, motionEvent.getDeviceId(), 0)
            elif action == MotionEvent.ACTION_MOVE:
                self.motionRecognizer.processDraggedMotionEvent(x, y, motionEvent.getDeviceId(), 0)
        except Exception as e:
            self.logUtil.put(self.commonStrings.EXCEPTION, self, self.commonStrings.PROCESS, e)
# from android.view.MotionEvent import MotionEvent
# from org.allbinary.input.motion.AllMotionRecognizer import AllMotionRecognizer
# from org.allbinary.input.motion.MotionRecognizer import MotionRecognizer
# from org.allbinary.logic.NullUtil import NullUtil
# from org.allbinary.logic.communication.log.LogUtil import LogUtil


def _GameInputMotionEventProcessorAPI1_instance():
    from ab.org.allbinary.logic.NullUtil import NullUtil
    return NullUtil.getInstance().NULL_OBJECT

lazy_static(GameInputMotionEventProcessorAPI1, "instance", _GameInputMotionEventProcessorAPI1_instance)

