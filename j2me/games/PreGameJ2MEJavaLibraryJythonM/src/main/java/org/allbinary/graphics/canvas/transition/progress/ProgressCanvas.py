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
# package org.allbinary.graphics.canvas.transition.progress

from __future__ import absolute_import, division, print_function, unicode_literals

from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_divide
from ab.java.lang.JavaRuntimeStatic import java_bases
from ab.org.allbinary.canvas.RunnableCanvas import RunnableCanvas
from ab.org.allbinary.graphics.font.UpdateMyFontInterface import UpdateMyFontInterface
from ab.org.allbinary.graphics.paint.PaintableInterface import PaintableInterface


@java_inherited_overloads
class ProgressCanvas(object):
    __metaclass__ = __import__("ab.java.lang.JavaRuntimeStatic", fromlist=["java_class_with_bases"]).java_class_with_bases(java_bases(RunnableCanvas, PaintableInterface, UpdateMyFontInterface))
    def _java_defaults(self):
        vars(self).setdefault("hasPainted", False)
        vars(self).setdefault("backgroundBasicColor", None)
        vars(self).setdefault("GAUGE_PAINTABLE", None)
        vars(self).setdefault("maxValue", 0.0)
        vars(self).setdefault("gauge", None)
        vars(self).setdefault("TEXT", None)
        vars(self).setdefault("updateMyFontProcessor", None)
        vars(self).setdefault("myFontProcessor", None)
        vars(self).setdefault("allbinaryMidlet", None)
        vars(self).setdefault("value", 0.0)
        vars(self).setdefault("text", None)
        vars(self).setdefault("background", False)
        vars(self).setdefault("paintable", None)
        vars(self).setdefault("inProgress", False)
        vars(self).setdefault("IN_GAME_PROCESSOR", None)
        vars(self).setdefault("inGameProcessor", None)
        vars(self).setdefault("progressEndListener", None)
        vars(self).setdefault("backgroundLabel", None)
        vars(self).setdefault("START_BACKGROUND", None)
        vars(self).setdefault("ADD_PORTION", None)
        vars(self).setdefault("ADD_EARLY_PORTION", None)

    def _init_fields(self):
        from ab.org.allbinary.canvas.Processor import Processor
        from ab.org.allbinary.graphics.font.UpdateMyFontProcessor import UpdateMyFontProcessor
        from ab.org.allbinary.midlet.AllBinaryMidlet import AllBinaryMidlet
        from ab.org.allbinary.thread.PathFindingThreadPool import PathFindingThreadPool
        from ab.org.allbinary.thread.ThreadPool import ThreadPool
        if "hasPainted" not in vars(self): self.hasPainted = False
        if "backgroundBasicColor" not in vars(self): self.backgroundBasicColor = None
        self.GAUGE_PAINTABLE = ProgressPaintable(self)
        self.maxValue = 100.0
        if "gauge" not in vars(self): self.gauge = None
        self.TEXT = self.commonStrings.LOADING
        self.updateMyFontProcessor = UpdateMyFontProcessor(self)
        self.myFontProcessor = self.updateMyFontProcessor
        self.allbinaryMidlet = AllBinaryMidlet.getNullInstance()
        if "value" not in vars(self): self.value = 0.0
        self.text = self.TEXT
        self.background = True
        self.paintable = self.GAUGE_PAINTABLE
        self.inProgress = False
        self.IN_GAME_PROCESSOR = (Processor()  # Java anonymous class body:
#         self.pathFindingThreadPool: ThreadPool = PathFindingThreadPool.getInstance()
#         
# 
#         # throws Exception
#         def process(self) -> None:
#             self.pathFindingThreadPool.runAPriorityTask()
)
        self.inGameProcessor = Processor.getInstance()
        self.progressEndListener = ProgressEndListener.instance
        self.backgroundLabel = "Background AI Game Loading..."
        self.START_BACKGROUND = "startBackground"
        self.ADD_PORTION = "addPortion"
        self.ADD_EARLY_PORTION = "addEarlyPortion"
    

    def __init__(self, title, backgroundBasicColor, foregroundBasicColor):
        ProgressCanvas._java_defaults(self)
        from ab.javax.microedition.lcdui.NullCommandListener import NullCommandListener
        from ab.org.allbinary.graphics.color.BasicColor import BasicColor
        from ab.org.allbinary.graphics.displayable.CanvasStrings import CanvasStrings
        from ab.org.allbinary.graphics.form.item.ABCustomGaugeItem import ABCustomGaugeItem
        from ab.org.allbinary.logic.string.StringUtil import StringUtil
        super(ProgressCanvas, self).__init__(NullCommandListener.NULL_COMMAND_LISTENER, CanvasStrings.getInstance().EMPTY_CHILD_NAME_LIST, False)
        ProgressCanvas._init_fields(self)
        self.backgroundBasicColor = backgroundBasicColor
        self.gauge = ABCustomGaugeItem(StringUtil.getInstance().EMPTY_STRING, int(self.maxValue), 0, backgroundBasicColor, foregroundBasicColor)
    

    def updateMeasurement(self, graphics):
        from ab.javax.microedition.lcdui.Font import Font
        from ab.javax.microedition.lcdui.Graphics import Graphics
        from ab.org.allbinary.graphics.font.MyFontProcessor import MyFontProcessor
        font = graphics.getFont()
        self.gauge.setHeight(font.getHeight() + 2)
        self.myFontProcessor = MyFontProcessor.getInstance()
    

    def init(self, gameMidlet):
        from ab.org.allbinary.midlet.AllBinaryMidlet import AllBinaryMidlet
        self.allbinaryMidlet = gameMidlet
    

    # throws Exception
    def update(self, graphics):
        from ab.javax.microedition.lcdui.Graphics import Graphics
        pass
    

    def initCommands(self, cmdListener):
        from ab.javax.microedition.lcdui.CommandListener import CommandListener
        pass
    

    def getMaxValue(self):
        return self.maxValue
    

    def start(self):
        from ab.org.allbinary.canvas.Processor import Processor
        self.logUtil.putF(self.commonStrings.START, self, self.commonStrings.START_METHOD_NAME)
        self.setBackground(True)
        self.gauge.setHeight(30)
        self.gauge.setLabel(self.commonStrings.PLEASE_WAIT)
        self.setText(self.TEXT)
        self.setValue(0)
        self.inGameProcessor = Processor.getInstance()
        self.paintable = self.GAUGE_PAINTABLE
        self.inProgress = True
    

    def startBackground(self, background):
        from ab.org.allbinary.canvas.Processor import Processor
        self.logUtil.putF(self.commonStrings.START, self, self.START_BACKGROUND)
        self.setBackground(background)
        self.myFontProcessor = self.updateMyFontProcessor
        self.gauge.setLabel(self.backgroundLabel)
        self.setText(self.TEXT)
        self.setValue(0)
        self.inGameProcessor = Processor.getInstance()
        self.paintable = self.GAUGE_PAINTABLE
    

    def endActual(self):
        from ab.javax.microedition.lcdui.NullCanvas import NullCanvas
        from ab.org.allbinary.game.commands.GameCommandsFactory import GameCommandsFactory
        self.allbinaryMidlet.commandAction(GameCommandsFactory.getInstance().SHOW_GAME_CANVAS, NullCanvas.NULL_CANVAS)
        self.inProgress = False
        self.inGame()
    

    def inGame(self):
        self.progressEndListener.onEndEvent()
        self.inGameProcessor = self.IN_GAME_PROCESSOR
    

    def end(self):
        from ab.org.allbinary.graphics.paint.NullPaintable import NullPaintable
        self.logUtil.putF(self.commonStrings.START, self, self.commonStrings.END_METHOD_NAME)
        self.gauge.setValue(self.getMaxValue())
        self.endActual()
        self.paintable = NullPaintable.getInstance()
    

    def endFromInitialLazyLoadingComplete(self):
        self.progressEndListener.onEndEvent()
        self.gauge.setValue(self.getMaxValue())
        self.inGameProcessor = self.IN_GAME_PROCESSOR
    

    def isInGame(self):
        if self.inGameProcessor == self.IN_GAME_PROCESSOR:
            return True
        return False
    

    def endIfPaintedSinceStart(self):
        pass
    

    def addEarlyPortion(self, value, text, index):
        from ab.org.allbinary.logic.math.SmallIntegerSingletonFactory import SmallIntegerSingletonFactory
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        self.setText(unicode(StringMaker().append(text).append(unicode(SmallIntegerSingletonFactory.getInstance().getAt(index)))))
        self.gauge.setValue(self.gauge.getValue() + self.getMaxValue() / float(value))
    

    def addPortion(self, value, text, index):
        from ab.org.allbinary.logic.communication.log.PreLogUtil import PreLogUtil
        from ab.org.allbinary.logic.math.SmallIntegerSingletonFactory import SmallIntegerSingletonFactory
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        self.setText(unicode(StringMaker().append(text).append(unicode(SmallIntegerSingletonFactory.getInstance().getAt(index)))))
        PreLogUtil.put(self.text, self, self.ADD_PORTION)
        self.gauge.setValue(self.gauge.getValue() + self.getMaxValue() / float(value))
    

    def addNormalPortion(self, value, text):
        from ab.org.allbinary.logic.communication.log.PreLogUtil import PreLogUtil
        if self.text != text:
            PreLogUtil.put(text, self, self.ADD_PORTION)
        self.setText(text)
        self.gauge.setValue(self.gauge.getValue() + self.getMaxValue() / float(value))
    

    def setValue(self, value):
        self.value = float(value)
        self.gauge.setValue(float(value))
    

    def paint(self, graphics):
        from ab.javax.microedition.lcdui.Graphics import Graphics
        self.paintable.paint(graphics)
    

    def paint2(self, graphics):
        from ab.javax.microedition.lcdui.Graphics import Graphics
        self.myFontProcessor.process(graphics)
        graphics.setColor(int(self.backgroundBasicColor))
        graphics.fillRect(0, 0, self.displayInfo.getLastWidth(), self.displayInfo.getLastHeight())
        self.gauge.paintXY(graphics, 0, 0)
        self.hasPainted = True
    

    def paintThreed(self, graphics):
        from ab.javax.microedition.lcdui.Graphics import Graphics
        pass
    

    def getValue(self):
        return self.value
    

    def setText(self, text):
        self.text = text
    

    def getText(self):
        return self.text
    

    def setBackground(self, background):
        self.background = background
    

    def isBackground(self):
        return self.background
# from javax.microedition.lcdui.CommandListener import CommandListener
# from javax.microedition.lcdui.Font import Font
# from javax.microedition.lcdui.Graphics import Graphics
# from javax.microedition.lcdui.NullCanvas import NullCanvas
# from javax.microedition.lcdui.NullCommandListener import NullCommandListener
# from org.allbinary.canvas.Processor import Processor
# from org.allbinary.game.commands.GameCommandsFactory import GameCommandsFactory
# from org.allbinary.graphics.color.BasicColor import BasicColor
# from org.allbinary.graphics.displayable.CanvasStrings import CanvasStrings
# from org.allbinary.graphics.font.MyFontProcessor import MyFontProcessor
# from org.allbinary.graphics.font.UpdateMyFontProcessor import UpdateMyFontProcessor
# from org.allbinary.graphics.form.item.ABCustomGaugeItem import ABCustomGaugeItem
# from org.allbinary.graphics.paint.NullPaintable import NullPaintable
# from org.allbinary.graphics.paint.Paintable import Paintable
# from org.allbinary.logic.communication.log.PreLogUtil import PreLogUtil
# from org.allbinary.logic.math.SmallIntegerSingletonFactory import SmallIntegerSingletonFactory
# from org.allbinary.logic.string.StringMaker import StringMaker
# from org.allbinary.logic.string.StringUtil import StringUtil
# from org.allbinary.midlet.AllBinaryMidlet import AllBinaryMidlet
# from org.allbinary.thread.PathFindingThreadPool import PathFindingThreadPool
# from org.allbinary.thread.ThreadPool import ThreadPool
from ab.org.allbinary.graphics.canvas.transition.progress.ProgressPaintable import ProgressPaintable
from ab.org.allbinary.graphics.canvas.transition.progress.ProgressEndListener import ProgressEndListener


