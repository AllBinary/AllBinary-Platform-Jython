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
# package org.allbinary.game.displayable.canvas

from __future__ import absolute_import, division, print_function, unicode_literals

from ab.java.lang.JavaRuntimeStatic import java_super_call
from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_predicate
import threading
from ab.org.allbinary.game.displayable.canvas.CommandFormInputProcessor import CommandFormInputProcessor


@java_inherited_overloads
class ImmediateCommandFormInputProcessor(CommandFormInputProcessor):
    _lock = threading.RLock()
    def _java_defaults(self):
        vars(self).setdefault("timeHelper", None)
        vars(self).setdefault("gameCommandCanvas", None)

    def _init_fields(self):
        from ab.org.allbinary.time.TimeDelayHelper import TimeDelayHelper
        self.timeHelper = TimeDelayHelper(25)
        if "gameCommandCanvas" not in vars(self): self.gameCommandCanvas = None
    

    def __init__(self, gameKeyEventList, playerInputId, gameCommandCanvas, form):
        ImmediateCommandFormInputProcessor._java_defaults(self)
        from ab.org.allbinary.graphics.form.ScrollSelectionForm import ScrollSelectionForm
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        super(ImmediateCommandFormInputProcessor, self).__init__(gameKeyEventList, playerInputId, gameCommandCanvas, form)
        ImmediateCommandFormInputProcessor._init_fields(self)
        self.gameCommandCanvas = gameCommandCanvas
    

    def onPressGameKeyEvent(self, gameKeyEvent):
        with self._lock:
            return ImmediateCommandFormInputProcessor.__dict__["_onPressGameKeyEvent_unlocked"].__get__(self, ImmediateCommandFormInputProcessor)(gameKeyEvent)

    def _onPressGameKeyEvent_unlocked(self, gameKeyEvent):
        from ab.org.allbinary.game.input.event.GameKeyEvent import GameKeyEvent
        try:
            java_super_call(super(ImmediateCommandFormInputProcessor, self), "onPressGameKeyEvent", gameKeyEvent)
            if java_predicate(self.timeHelper, "isTimeTNT"):
                self.processInputList()
                self.gameCommandCanvas.repaintBehavior.onChangeRepaint(self.getCanvas())
        except Exception as e:
            self.logUtil.put(self.commonStrings.EXCEPTION, self, self.gameInputStrings.ON_PRESS_GAME_KEY, e)
    

    def onDownGameKeyEvent(self, gameKeyEvent):
        with self._lock:
            return ImmediateCommandFormInputProcessor.__dict__["_onDownGameKeyEvent_unlocked"].__get__(self, ImmediateCommandFormInputProcessor)(gameKeyEvent)

    def _onDownGameKeyEvent_unlocked(self, gameKeyEvent):
        from ab.org.allbinary.game.input.event.GameKeyEvent import GameKeyEvent
        try:
            java_super_call(super(ImmediateCommandFormInputProcessor, self), "onDownGameKeyEvent", gameKeyEvent)
            if java_predicate(self.timeHelper, "isTimeTNT"):
                self.processInputList()
                self.gameCommandCanvas.repaintBehavior.onChangeRepaint(self.getCanvas())
        except Exception as e:
            self.logUtil.put(self.commonStrings.EXCEPTION, self, self.gameInputStrings.ON_DOWN_GAME_KEY, e)
    

    def onUpGameKeyEvent(self, gameKeyEvent):
        with self._lock:
            return ImmediateCommandFormInputProcessor.__dict__["_onUpGameKeyEvent_unlocked"].__get__(self, ImmediateCommandFormInputProcessor)(gameKeyEvent)

    def _onUpGameKeyEvent_unlocked(self, gameKeyEvent):
        from ab.org.allbinary.game.input.event.GameKeyEvent import GameKeyEvent
        try:
            java_super_call(super(ImmediateCommandFormInputProcessor, self), "onUpGameKeyEvent", gameKeyEvent)
            if java_predicate(self.timeHelper, "isTimeTNT"):
                self.processInputList()
                self.gameCommandCanvas.repaintBehavior.onChangeRepaint(self.getCanvas())
        except Exception as e:
            self.logUtil.put(self.commonStrings.EXCEPTION, self, self.gameInputStrings.ON_UP_GAME_KEY, e)
    

    def onMotionGestureEvent(self, motionGestureEvent):
        from ab.org.allbinary.input.motion.gesture.observer.MotionGestureEvent import MotionGestureEvent
        try:
            java_super_call(super(ImmediateCommandFormInputProcessor, self), "onMotionGestureEvent", motionGestureEvent)
            if java_predicate(self.timeHelper, "isTimeTNT"):
                self.processInputList()
                self.gameCommandCanvas.repaintBehavior.onChangeRepaint(self.getCanvas())
        except Exception as e:
            self.logUtil.put(self.commonStrings.EXCEPTION, self, "onMotionGestureEvent", e)
# from org.allbinary.game.input.event.GameKeyEvent import GameKeyEvent
# from org.allbinary.graphics.form.ScrollSelectionForm import ScrollSelectionForm
# from org.allbinary.input.motion.gesture.observer.MotionGestureEvent import MotionGestureEvent
# from org.allbinary.time.TimeDelayHelper import TimeDelayHelper
# from org.allbinary.util.BasicArrayList import BasicArrayList


