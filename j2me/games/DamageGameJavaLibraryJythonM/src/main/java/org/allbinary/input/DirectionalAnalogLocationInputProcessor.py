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
# package org.allbinary.input

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import java_bases
from ab.org.allbinary.android.input.motion.AnalogLocationInputProcessor import AnalogLocationInputProcessor
from ab.org.allbinary.game.input.GameKeyEventSourceInterface import GameKeyEventSourceInterface


@java_inherited_overloads
class DirectionalAnalogLocationInputProcessor(object):
    __metaclass__ = __import__("ab.java.lang.JavaRuntimeStatic", fromlist=["java_class_with_bases"]).java_class_with_bases(java_bases(AnalogLocationInputProcessor, GameKeyEventSourceInterface))
    def _java_defaults(self):
        vars(self).setdefault("logUtil", None)
        vars(self).setdefault("inputProcessorArray", None)
        vars(self).setdefault("gameKeyFactory", None)
        vars(self).setdefault("leftGameKeyEvent", None)
        vars(self).setdefault("rightGameKeyEvent", None)
        vars(self).setdefault("upGameKeyEvent", None)
        vars(self).setdefault("downGameKeyEvent", None)
        vars(self).setdefault("leftTriggerGameKeyEvent", None)
        vars(self).setdefault("rightTriggerGameKeyEvent", None)

    def _init_fields(self):
        from ab.org.allbinary.game.input.GameKeyFactory import GameKeyFactory
        from ab.org.allbinary.game.input.event.GameKeyEvent import GameKeyEvent
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        self.logUtil = LogUtil.getInstance()
        if "inputProcessorArray" not in vars(self): self.inputProcessorArray = None
        self.gameKeyFactory = GameKeyFactory.getInstance()
        self.leftGameKeyEvent = GameKeyEvent.NONE
        self.rightGameKeyEvent = GameKeyEvent.NONE
        self.upGameKeyEvent = GameKeyEvent.NONE
        self.downGameKeyEvent = GameKeyEvent.NONE
        self.leftTriggerGameKeyEvent = GameKeyEvent.NONE
        self.rightTriggerGameKeyEvent = GameKeyEvent.NONE
    

    @java_hints(inputProcessorArray="list[GameInputProcessor]")
    def __init__(self, inputProcessorArray):
        DirectionalAnalogLocationInputProcessor._java_defaults(self)
        from ab.org.allbinary.game.input.GameInputProcessor import GameInputProcessor
        from ab.org.allbinary.game.input.event.GameKeyEventFactory import GameKeyEventFactory
        from ab.org.allbinary.string.CommonStrings import CommonStrings
        super(DirectionalAnalogLocationInputProcessor, self).__init__()
        DirectionalAnalogLocationInputProcessor._init_fields(self)
        self.inputProcessorArray = inputProcessorArray
        try:
            self.leftGameKeyEvent = GameKeyEventFactory.getInstance().getInstanceForInput(self, self.gameKeyFactory.LEFT)
            self.rightGameKeyEvent = GameKeyEventFactory.getInstance().getInstanceForInput(self, self.gameKeyFactory.RIGHT)
            self.upGameKeyEvent = GameKeyEventFactory.getInstance().getInstanceForInput(self, self.gameKeyFactory.UP)
            self.downGameKeyEvent = GameKeyEventFactory.getInstance().getInstanceForInput(self, self.gameKeyFactory.DOWN)
            self.leftTriggerGameKeyEvent = GameKeyEventFactory.getInstance().getInstanceForInput(self, self.gameKeyFactory.KEY_NUM0)
            self.rightTriggerGameKeyEvent = GameKeyEventFactory.getInstance().getInstanceForInput(self, self.gameKeyFactory.KEY_NUM5)
        except (Exception, __import__('java.lang', fromlist=['Exception']).Exception) as e:
            commonStrings = CommonStrings.getInstance()
            self.logUtil.put(commonStrings.EXCEPTION, self, commonStrings.CONSTRUCTOR, e)
    

    @java_hints(allbinaryLayerManager="AllBinaryLayerManager", analogLocationInput="AnalogLocationInput")
    def process(self, allbinaryLayerManager, analogLocationInput):
        from ab.org.allbinary.game.input.analog.AnalogLocationInput import AnalogLocationInput
        from ab.org.allbinary.graphics.CustomGPoint import CustomGPoint
        from ab.org.allbinary.layer.AllBinaryLayerManager import AllBinaryLayerManager
        from ab.org.allbinary.string.CommonStrings import CommonStrings
        try:
            customGPoint = None
            customGPoint = analogLocationInput.getCustomGPoint()
            x = customGPoint.getX()
            y = customGPoint.getY()
            leftTrigger = analogLocationInput.getLeftTrigger()
            rightTrigger = analogLocationInput.getRightTrigger()
            if x < 0:
                self.inputProcessorArray[self.leftGameKeyEvent.getKey()].processAnalog(allbinaryLayerManager, self.leftGameKeyEvent, x)
            elif x > 0:
                self.inputProcessorArray[self.rightGameKeyEvent.getKey()].processAnalog(allbinaryLayerManager, self.rightGameKeyEvent, x)
            if y < 0:
                self.inputProcessorArray[self.downGameKeyEvent.getKey()].processAnalog(allbinaryLayerManager, self.downGameKeyEvent, y)
            elif y > 0:
                self.inputProcessorArray[self.upGameKeyEvent.getKey()].processAnalog(allbinaryLayerManager, self.upGameKeyEvent, y)
            if leftTrigger > 0:
                self.inputProcessorArray[self.leftTriggerGameKeyEvent.getKey()].processAnalog(allbinaryLayerManager, self.leftTriggerGameKeyEvent, leftTrigger)
            if rightTrigger > 0:
                self.inputProcessorArray[self.rightTriggerGameKeyEvent.getKey()].processAnalog(allbinaryLayerManager, self.rightTriggerGameKeyEvent, rightTrigger)
        except (Exception, __import__('java.lang', fromlist=['Exception']).Exception) as e:
            commonStrings = CommonStrings.getInstance()
            self.logUtil.put("Unable to process analog input", self, commonStrings.PROCESS, e)
    

    def getSourceId(self):
        return 0
# from org.allbinary.game.input.GameInputProcessor import GameInputProcessor
# from org.allbinary.game.input.GameKeyFactory import GameKeyFactory
# from org.allbinary.game.input.analog.AnalogLocationInput import AnalogLocationInput
# from org.allbinary.game.input.event.GameKeyEvent import GameKeyEvent
# from org.allbinary.game.input.event.GameKeyEventFactory import GameKeyEventFactory
# from org.allbinary.graphics.CustomGPoint import CustomGPoint
# from org.allbinary.layer.AllBinaryLayerManager import AllBinaryLayerManager
# from org.allbinary.logic.communication.log.LogUtil import LogUtil
# from org.allbinary.string.CommonStrings import CommonStrings


