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
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_super_call
from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_predicate
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import java_substring, java_last_index_of, java_split, java_get_bytes, java_new_string, java_int_to_string
from ab.org.allbinary.game.displayable.canvas.BasicMenuInputProcessor import BasicMenuInputProcessor


#In general allow scrolling of the menu and selection the center item
@java_inherited_overloads
class CommandFormInputProcessor(BasicMenuInputProcessor):
    def _java_defaults(self):
        vars(self).setdefault("MOTION_GESTURE_SOURCE_ID", 0)
        vars(self).setdefault("CLICK_DELAY", 0)
        vars(self).setdefault("clickTimeHelper", None)
        vars(self).setdefault("DOUBLE_CLICK_DELAY", 0)
        vars(self).setdefault("doubleClickTimeHelper", None)
        vars(self).setdefault("isSingleKeyProcessing", False)
        vars(self).setdefault("form", None)
        vars(self).setdefault("hasPressed", False)
        vars(self).setdefault("PROCESS_COMMAND", None)
        vars(self).setdefault("NAME_LABEL", None)

    def _init_fields(self):
        from ab.org.allbinary.game.configuration.feature.InputFeatureFactory import InputFeatureFactory
        from ab.org.allbinary.game.input.event.GameKeyEventFactory import GameKeyEventFactory
        from ab.org.allbinary.time.TimeDelayHelper import TimeDelayHelper
        self.MOTION_GESTURE_SOURCE_ID = GameKeyEventFactory.getInstance().MOTION_GESTURE_SOURCE_ID
        self.CLICK_DELAY = 150
        self.clickTimeHelper = TimeDelayHelper(self.CLICK_DELAY)
        self.DOUBLE_CLICK_DELAY = 1200
        self.doubleClickTimeHelper = TimeDelayHelper(self.DOUBLE_CLICK_DELAY)
        self.isSingleKeyProcessing = java_predicate(InputFeatureFactory.getInstance(), "isSingleKeyProcessing")
        if "form" not in vars(self): self.form = None
        self.hasPressed = False
        self.PROCESS_COMMAND = "processCommand"
        self.NAME_LABEL = " ScrollSelectionForm: "
    

    @java_hints(gameKeyEventList="BasicArrayList", playerInputId="int", gameCanvas="MyCanvas", form="ScrollSelectionForm")
    def __init__(self, gameKeyEventList, playerInputId, gameCanvas, form):
        CommandFormInputProcessor._java_defaults(self)
        from ab.org.allbinary.graphics.displayable.MyCanvas import MyCanvas
        from ab.org.allbinary.graphics.form.ScrollSelectionForm import ScrollSelectionForm
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        super(CommandFormInputProcessor, self).__init__(gameKeyEventList, playerInputId, gameCanvas)
        CommandFormInputProcessor._init_fields(self)
        self.form = form
    

    # throws Exception
    @java_hints(key="int")
    def processInput(self, key):
        from ab.javax.microedition.lcdui.Canvas import Canvas
        from ab.org.allbinary.media.audio.PrimaryPlayerQueueFactory import PrimaryPlayerQueueFactory
        from ab.org.allbinary.media.audio.SelectSound import SelectSound
        if key == Canvas.LEFT or key == Canvas.RIGHT or key == Canvas.UP or key == Canvas.DOWN:
            PrimaryPlayerQueueFactory.getInstance().add(SelectSound.getInstance())
            self.form.processInputKey(key)
            return 1
        elif key == Canvas.FIRE:
            PrimaryPlayerQueueFactory.getInstance().add(SelectSound.getInstance())
            return self.processCommand()
        return 0
    

    def processCommand(self):
        from ab.org.allbinary.game.displayable.canvas.CommandRunnable import CommandRunnable
        from ab.org.allbinary.game.displayable.canvas.CommandRunnable import CommandRunnable
        from ab.javax.microedition.lcdui.Command import Command
        from ab.org.allbinary.game.commands.GameCommandsFactory import GameCommandsFactory
        from ab.org.allbinary.game.configuration.feature.Features import Features
        from ab.org.allbinary.game.layer.SWTUtil import SWTUtil
        from ab.org.allbinary.graphics.form.CommandCurrentSelectionForm import CommandCurrentSelectionForm
        from ab.org.allbinary.graphics.opengles.OpenGLFeatureFactory import OpenGLFeatureFactory
        from ab.org.allbinary.thread.PrimaryThreadPool import PrimaryThreadPool
        commandCurrentSelectionForm = self.form
        command = commandCurrentSelectionForm.getSelectedCommand()
        self.logUtil.putF(unicode(command), self, self.PROCESS_COMMAND)
        features = Features.getInstance()
        openGLFeatureFactory = OpenGLFeatureFactory.getInstance()
        if SWTUtil.isSWT and features.isFeature(openGLFeatureFactory.OPENGL) and command is not GameCommandsFactory.getInstance().EXIT_COMMAND:
            CommandRunnable(self, command).run()
        else:
            PrimaryThreadPool.getInstance().runTask(CommandRunnable(self, command))
        if command is GameCommandsFactory.getInstance().QUIT_COMMAND:
            return -1
        else:
            return 1
    

    # throws Exception
    def processInputList(self):
        from ab.org.allbinary.game.input.event.GameKeyEvent import GameKeyEvent
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        try:
            motionInputsIndex = self.processMotionInputs()
            list_ = self.getGameKeyEventList()
            size = list_.size()
            key = 0
            gameKeyEvent = None
            for index in range(0, size):
                gameKeyEvent = list_.objectArray[index]
                key = gameKeyEvent.getKey()
                if gameKeyEvent.getSourceId() != self.MOTION_GESTURE_SOURCE_ID:
                    if self.processInput(key) == 1:
                        break
            self.clear()
            if size > 0 or motionInputsIndex >= 0:
                return 1
            else:
                return -1
        except (Exception, __import__('java.lang', fromlist=['Exception']).Exception) as e:
            self.logUtil.put(self.commonStrings.EXCEPTION, self, self.gameInputStrings.PROCESS_INPUT, e)
            return -1
    

    # throws Exception
    def processMotionInputs(self):
        from ab.org.allbinary.input.motion.gesture.observer.MotionGestureEvent import MotionGestureEvent
        lastIndex = (_jw if [_jw for _jw in (self.motionGestureEventList.size() - 1,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000)
        if lastIndex >= 0:
            motionGestureEvent = self.motionGestureEventList.objectArray[lastIndex]
            self.processMotionInput(motionGestureEvent)
        self.motionGestureEventList.clear()
        return lastIndex
    

    # throws Exception
    @java_hints(motionGestureEvent="MotionGestureEvent")
    def processMotionInput(self, motionGestureEvent):
        from ab.org.allbinary.graphics.GPoint import GPoint
        from ab.org.allbinary.input.motion.gesture.MotionGestureInput import MotionGestureInput
        from ab.org.allbinary.input.motion.gesture.TouchMotionGestureFactory import TouchMotionGestureFactory
        from ab.org.allbinary.input.motion.gesture.observer.MotionGestureEvent import MotionGestureEvent
        from ab.org.allbinary.media.audio.PrimaryPlayerQueueFactory import PrimaryPlayerQueueFactory
        from ab.org.allbinary.media.audio.SelectSound import SelectSound
        touchMotionGestureFactory = TouchMotionGestureFactory.getInstance()
        motionGestureInput = motionGestureEvent.getMotionGesture()
        if motionGestureInput is touchMotionGestureFactory.RELEASED:
            point = motionGestureEvent.getCurrentPoint()
            if self.form.isInForm(point):
                index = self.form.getSelectedIndexForPoint(point)
                if index != -1:
                    PrimaryPlayerQueueFactory.getInstance().add(SelectSound.getInstance())
                    if index == self.form.getSelectedIndex():
                        if java_predicate(self.clickTimeHelper, "isTimeTNT"):
                            self.processCommand()
                    else:
                        self.form.setSelectedIndex(index)
                else:
                    pass
            if self.hasPressed:
                if not (java_predicate(self.doubleClickTimeHelper, "isTimeTNT")):
                    self.logUtil.putF("Double Press", self, self.gameInputStrings.PROCESS_MOTION_INPUT)
                    self.processCommand()
                self.doubleClickTimeHelper.delay = self.DOUBLE_CLICK_DELAY
                self.doubleClickTimeHelper.setStartTimeTNT()
            self.hasPressed = False
        elif motionGestureInput is touchMotionGestureFactory.PRESSED:
            self.doubleClickTimeHelper.delay = 0
            self.hasPressed = True
    

    def toString(self):
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        return unicode(StringMaker().append(java_super_call(super(CommandFormInputProcessor, self), "toString")).append(self.NAME_LABEL).append(unicode(self.form)))

    def __str__(self):
        return self.toString()
# from javax.microedition.lcdui.Canvas import Canvas
# from javax.microedition.lcdui.Command import Command
# from org.allbinary.game.commands.GameCommandsFactory import GameCommandsFactory
# from org.allbinary.game.configuration.feature.Features import Features
# from org.allbinary.game.configuration.feature.InputFeatureFactory import InputFeatureFactory
# from org.allbinary.game.input.event.GameKeyEvent import GameKeyEvent
# from org.allbinary.game.input.event.GameKeyEventFactory import GameKeyEventFactory
# from org.allbinary.game.layer.SWTUtil import SWTUtil
# from org.allbinary.graphics.GPoint import GPoint
# from org.allbinary.graphics.displayable.MyCanvas import MyCanvas
# from org.allbinary.graphics.form.CommandCurrentSelectionForm import CommandCurrentSelectionForm
# from org.allbinary.graphics.form.ScrollSelectionForm import ScrollSelectionForm
# from org.allbinary.graphics.opengles.OpenGLFeatureFactory import OpenGLFeatureFactory
# from org.allbinary.input.motion.gesture.MotionGestureInput import MotionGestureInput
# from org.allbinary.input.motion.gesture.TouchMotionGestureFactory import TouchMotionGestureFactory
# from org.allbinary.input.motion.gesture.observer.MotionGestureEvent import MotionGestureEvent
# from org.allbinary.logic.string.StringMaker import StringMaker
# from org.allbinary.media.audio.PrimaryPlayerQueueFactory import PrimaryPlayerQueueFactory
# from org.allbinary.media.audio.SelectSound import SelectSound
# from org.allbinary.thread.PrimaryThreadPool import PrimaryThreadPool
# from org.allbinary.time.TimeDelayHelper import TimeDelayHelper
# from org.allbinary.util.BasicArrayList import BasicArrayList


