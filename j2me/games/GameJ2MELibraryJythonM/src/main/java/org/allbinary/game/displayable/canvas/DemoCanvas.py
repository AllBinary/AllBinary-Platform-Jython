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

from ab.java.lang.JavaMonitor import java_monitor, java_wait
from ab.java.lang.JavaThread import JavaThread
from ab.java.lang.JavaRuntimeStatic import java_super_call
from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_predicate
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import java_substring, java_last_index_of, java_split, java_get_bytes, java_new_string, java_int_to_string
import threading
from ab.java.lang.JavaRuntimeStatic import java_bases
from ab.org.allbinary.canvas.RunnableCanvas import RunnableCanvas
from ab.org.allbinary.graphics.displayable.event.DisplayChangeEventListener import DisplayChangeEventListener
from ab.org.allbinary.game.displayable.canvas.GameCanvasRunnableInterface import GameCanvasRunnableInterface
from ab.org.allbinary.game.displayable.canvas.MenuListener import MenuListener
from ab.org.allbinary.game.displayable.canvas.DemoPaintableInterface import DemoPaintableInterface


@java_inherited_overloads
class DemoCanvas(object):
    __metaclass__ = __import__("ab.java.lang.JavaRuntimeStatic", fromlist=["java_class_with_bases"]).java_class_with_bases(java_bases(RunnableCanvas, GameCanvasRunnableInterface, MenuListener, DisplayChangeEventListener, DemoPaintableInterface))
    id = 0
    BOT_GAME_STATS = "Bot Game Statistics: "
    TYPE = 3
    _lock = threading.RLock()
    def _java_defaults(self):
        vars(self).setdefault("basicColorFactory", None)
        vars(self).setdefault("myCommandsFactory", None)
        vars(self).setdefault("gameAdStateFactory", None)
        vars(self).setdefault("gameInputStrings", None)
        vars(self).setdefault("gameStateFactory", None)
        vars(self).setdefault("threadFactoryUtil", None)
        vars(self).setdefault("formUtil", None)
        vars(self).setdefault("fullscreenPaintable", None)
        vars(self).setdefault("basicGameDemoPaintable", None)
        vars(self).setdefault("specialAnimationInterface", None)
        vars(self).setdefault("paintedSpecialAnimationInterface", None)
        vars(self).setdefault("fullScreenUtil", None)
        vars(self).setdefault("gameCanvas", None)
        vars(self).setdefault("demoEnded", False)
        vars(self).setdefault("highScoresHelper", None)
        vars(self).setdefault("realHighScoresPaintable", None)
        vars(self).setdefault("highScoresPaintable", None)
        vars(self).setdefault("state", 0)
        vars(self).setdefault("canvasThread", None)
        vars(self).setdefault("timeDelayHelper", None)
        vars(self).setdefault("basicColor", None)
        vars(self).setdefault("abeClientInformation", None)
        vars(self).setdefault("highScoresFactoryInterface", None)
        vars(self).setdefault("menuInputProcessor", None)
        vars(self).setdefault("menuForm", None)
        vars(self).setdefault("gameInitializationInterfaceFactoryInterface", None)
        vars(self).setdefault("initialized", False)
        vars(self).setdefault("demoGameRunnable", None)
        vars(self).setdefault("defaultPaintableInterface", None)
        vars(self).setdefault("paintableInterface", None)
        vars(self).setdefault("overlayPaintable", None)
        vars(self).setdefault("progressPaintable", None)
        vars(self).setdefault("tempWait", 0)
        vars(self).setdefault("inputToGameKeyMapping", None)
        vars(self).setdefault("gameRunnable", None)
        vars(self).setdefault("isSingleKeyRepeatableProcessing", False)
        vars(self).setdefault("NONE", None)
        vars(self).setdefault("gameKeyEventFactory", None)
        vars(self).setdefault("lastKeyNotMapped", 0)
        vars(self).setdefault("SET_STATE", None)
        vars(self).setdefault("baseGameStatistics", None)

    def _init_fields(self):
        from ab.org.allbinary.animation.special.SpecialAnimation import SpecialAnimation
        from ab.org.allbinary.business.advertisement.GameAdStateFactory import GameAdStateFactory
        from ab.org.allbinary.canvas.FullScreenUtil import FullScreenUtil
        from ab.org.allbinary.canvas.GameStatisticsFactory import GameStatisticsFactory
        from ab.org.allbinary.game.configuration.feature.Features import Features
        from ab.org.allbinary.game.configuration.feature.InputFeatureFactory import InputFeatureFactory
        from ab.org.allbinary.game.input.GameInputStrings import GameInputStrings
        from ab.org.allbinary.game.input.GameKeyFactory import GameKeyFactory
        from ab.org.allbinary.game.input.PlatformInputMappingFactory import PlatformInputMappingFactory
        from ab.org.allbinary.game.input.event.GameKeyEventFactory import GameKeyEventFactory
        from ab.org.allbinary.game.score.HighScoresHelper import HighScoresHelper
        from ab.org.allbinary.game.score.HighScoresPaintable import HighScoresPaintable
        from ab.org.allbinary.game.state.GameStateFactory import GameStateFactory
        from ab.org.allbinary.graphics.canvas.transition.progress.ProgressCanvasFactory import ProgressCanvasFactory
        from ab.org.allbinary.graphics.color.BasicColorFactory import BasicColorFactory
        from ab.org.allbinary.graphics.displayable.command.MyCommandsFactory import MyCommandsFactory
        from ab.org.allbinary.graphics.displayable.screen.FullScreenPaintableFactory import FullScreenPaintableFactory
        from ab.org.allbinary.graphics.form.ScrollSelectionForm import ScrollSelectionForm
        from ab.org.allbinary.graphics.paint.NullPaintable import NullPaintable
        from ab.org.allbinary.graphics.paint.StatePaintableFactory import StatePaintableFactory
        from ab.org.allbinary.thread.NullThread import NullThread
        from ab.org.allbinary.thread.ThreadFactoryUtil import ThreadFactoryUtil
        from ab.org.allbinary.time.TimeDelayHelper import TimeDelayHelper
        self.basicColorFactory = BasicColorFactory.getInstance()
        self.myCommandsFactory = MyCommandsFactory.getInstance()
        self.gameAdStateFactory = GameAdStateFactory.getInstance()
        self.gameInputStrings = GameInputStrings.getInstance()
        self.gameStateFactory = GameStateFactory.getInstance()
        self.threadFactoryUtil = ThreadFactoryUtil.getInstance()
        self.formUtil = FormUtil.getInstance()
        self.fullscreenPaintable = FullScreenPaintableFactory.getInstance().paintable
        self.basicGameDemoPaintable = StatePaintableFactory.getInstance()
        self.specialAnimationInterface = SpecialAnimation.getInstance()
        self.paintedSpecialAnimationInterface = SpecialAnimation.getInstance()
        self.fullScreenUtil = FullScreenUtil.getInstance()
        self.gameCanvas = NullGameCanvas.getInstance()
        if "demoEnded" not in vars(self): self.demoEnded = False
        self.highScoresHelper = HighScoresHelper()
        self.realHighScoresPaintable = HighScoresPaintable()
        self.highScoresPaintable = NullPaintable.getInstance()
        self.state = 0
        self.canvasThread = NullThread.NULL_THREAD
        self.timeDelayHelper = TimeDelayHelper(6000)
        self.basicColor = self.basicColorFactory.RED
        if "abeClientInformation" not in vars(self): self.abeClientInformation = None
        if "highScoresFactoryInterface" not in vars(self): self.highScoresFactoryInterface = None
        self.menuInputProcessor = NoMenuInputProcessor.getInstance()
        self.menuForm = ScrollSelectionForm.getNullScrollSelectionForm()
        if "gameInitializationInterfaceFactoryInterface" not in vars(self): self.gameInitializationInterfaceFactoryInterface = None
        if "initialized" not in vars(self): self.initialized = False
        if "demoGameRunnable" not in vars(self): self.demoGameRunnable = None
        self.defaultPaintableInterface = NullPaintable.getInstance()
        self.paintableInterface = NullPaintable.getInstance()
        if "overlayPaintable" not in vars(self): self.overlayPaintable = None
        self.progressPaintable = ProgressCanvasFactory.getLazyInstance()
        self.tempWait = NullWaitGameRunnable.getInstance().WAIT
        self.inputToGameKeyMapping = PlatformInputMappingFactory.getInstance().getPersistentInputMappingInstance().getInputMapping()
        self.gameRunnable = NullWaitGameRunnable.getInstance()
        self.isSingleKeyRepeatableProcessing = Features.getInstance().isFeature(InputFeatureFactory.getInstance().SINGLE_KEY_REPEAT_PRESS)
        self.NONE = GameKeyFactory.getInstance().NONE
        self.gameKeyEventFactory = GameKeyEventFactory.getInstance()
        self.lastKeyNotMapped = -1
        self.SET_STATE = "setState"
        self.baseGameStatistics = GameStatisticsFactory.getInstance()
    

    @java_hints(abeClientInformation="AbeClientInformationInterface", commandListener="CommandListener", highScoresFactoryInterface="HighScoresFactoryInterface", paintable="Paintable", overlayPaintable="InitUpdatePaintable", gameInitializationInterfaceFactoryInterface="BasicBuildGameInitializerFactory", isContinue="bool")
    def __init__(self, abeClientInformation, commandListener, highScoresFactoryInterface, paintable, overlayPaintable, gameInitializationInterfaceFactoryInterface, isContinue):
        DemoCanvas._java_defaults(self)
        from ab.org.allbinary.game.displayable.canvas.NullWaitGameRunnable import NullWaitGameRunnable
        from ab.org.allbinary.game.displayable.canvas.DemoGameStartupRunnable import DemoGameStartupRunnable
        from ab.javax.microedition.lcdui.CommandListener import CommandListener
        from ab.org.allbinary.game.commands.GameCommandsFactory import GameCommandsFactory
        from ab.org.allbinary.game.configuration.event.ChangedGameFeatureListener import ChangedGameFeatureListener
        from ab.org.allbinary.game.configuration.feature.GameFeatureFactory import GameFeatureFactory
        from ab.org.allbinary.game.init.BasicBuildGameInitializerFactory import BasicBuildGameInitializerFactory
        from ab.org.allbinary.game.init.GameInitializationUtil import GameInitializationUtil
        from ab.org.allbinary.game.score.HighScoresFactoryInterface import HighScoresFactoryInterface
        from ab.org.allbinary.graphics.ResizableListenerHandler import ResizableListenerHandler
        from ab.org.allbinary.graphics.displayable.event.DisplayChangeEventHandler import DisplayChangeEventHandler
        from ab.org.allbinary.graphics.opengles.CurrentDisplayableFactory import CurrentDisplayableFactory
        from ab.org.allbinary.graphics.paint.InitUpdatePaintable import InitUpdatePaintable
        from ab.org.allbinary.graphics.paint.Paintable import Paintable
        from ab.org.allbinary.logic.system.security.licensing.AbeClientInformationInterface import AbeClientInformationInterface
        super(DemoCanvas, self).__init__(commandListener, CurrentDisplayableFactory.getInstance().DEFAULT_CHILD_NAME_LIST, True)
        DemoCanvas._init_fields(self)
        self.abeClientInformation = abeClientInformation
        self.setWait(NullWaitGameRunnable.getInstance().WAIT)
        self.gameInitializationInterfaceFactoryInterface = gameInitializationInterfaceFactoryInterface
        GameInitializationUtil.getInstance().initDemo(abeClientInformation, self, gameInitializationInterfaceFactoryInterface)
        ResizableListenerHandler.getInstance().fireEvent(False)
        self.overlayPaintable = overlayPaintable
        self.highScoresFactoryInterface = highScoresFactoryInterface
        self.setDefaultPaintableInterface(paintable)
        self.setPaintableInterface(self.getDefaultPaintableInterface())
        if isContinue:
            self.addCommand(GameCommandsFactory.getInstance().CONTINUE_COMMAND)
        if ChangedGameFeatureListener.getInstance().isChangedFeature(GameFeatureFactory.getInstance().SOUND):
            self.mediaInit()
        self.demoGameRunnable = DemoGameStartupRunnable(self)
        DisplayChangeEventHandler.getInstance().addListenerInterface(self)
    

    @java_hints(eventObject="AllBinaryEventObject")
    def onEvent(self, eventObject):
        from ab.org.allbinary.logic.communication.log.ForcedLogUtil import ForcedLogUtil
        from ab.org.allbinary.logic.util.event.AllBinaryEventObject import AllBinaryEventObject
        from ab.org.allbinary.logic.util.event.EventStrings import EventStrings
        ForcedLogUtil.log(EventStrings.getInstance().PERFORMANCE_MESSAGE, self)
    

    @java_hints(displayChangeEvent="DisplayChangeEvent")
    def onDisplayChangeEvent(self, displayChangeEvent):
        from ab.org.allbinary.graphics.Rectangle import Rectangle
        from ab.org.allbinary.graphics.displayable.event.DisplayChangeEvent import DisplayChangeEvent
        from ab.org.allbinary.graphics.form.FormType import FormType
        from ab.org.allbinary.graphics.form.FormTypeFactory import FormTypeFactory
        from ab.org.allbinary.graphics.form.ScrollSelectionForm import ScrollSelectionForm
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        try:
            self.logUtil.putF(unicode(StringMaker().append(self.commonLabels.START_LABEL).append(unicode(self.displayInfo))), self, self.canvasStrings.ON_DISPLAY_CHANGE_EVENT)
            scrollSelectionForm = self.getMenuForm()
            if scrollSelectionForm is not None:
                formType = FormTypeFactory.getInstance().getFormType()
                rectangle = self.formUtil.createFormRectangle()
                scrollSelectionForm.init(rectangle, formType)
            self.overlayPaintable.init()
        except (Exception, __import__('java.lang', fromlist=['Exception']).Exception) as e:
            self.logUtil.put(self.commonStrings.EXCEPTION, self, self.canvasStrings.ON_DISPLAY_CHANGE_EVENT, e)
    

    def getCustomCommands(self):
        from ab.org.allbinary.game.displayable.canvas.GameInputMappingCanvas import GameInputMappingCanvas
        from ab.org.allbinary.game.displayable.canvas.GameInputMappingCanvas import GameInputMappingCanvas
        from ab.org.allbinary.game.displayable.canvas.GameInputMappingCanvas import GameInputMappingCanvas
        from ab.org.allbinary.J2MEUtil import J2MEUtil
        from ab.org.allbinary.game.commands.GameCommandsFactory import GameCommandsFactory
        from ab.org.allbinary.game.layer.SWTUtil import SWTUtil
        from ab.org.allbinary.game.score.HighScoreCommands import HighScoreCommands
        from ab.org.allbinary.logic.system.os.OperatingSystemFactory import OperatingSystemFactory
        from ab.org.allbinary.logic.system.security.licensing.InApplicationPurchaseFactory import InApplicationPurchaseFactory
        from ab.org.allbinary.logic.system.security.licensing.LockableFeature import LockableFeature
        from ab.org.allbinary.logic.system.security.licensing.LockableFeatureFactory import LockableFeatureFactory
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        from ab.org.allbinary.util.BasicArrayListD import BasicArrayListD
        gameCommandsFactory = GameCommandsFactory.getInstance()
        if java_predicate(J2MEUtil, "isHTML"):
            commandArray = [gameCommandsFactory.START_COMMAND, HighScoreCommands.getInstance().DISPLAY, GameInputMappingCanvas.DISPLAY, gameCommandsFactory.DISPLAY_ABOUT]
            return commandArray
        else:
            commandList = BasicArrayListD()
            commandList.add(gameCommandsFactory.START_COMMAND)
            inApplicationPurchaseFactory = InApplicationPurchaseFactory.getInstance()
            if java_predicate(inApplicationPurchaseFactory, "isEnabled"):
                list_ = LockableFeatureFactory.getInstance().getList()
                if list_.size() > 0 and not (inApplicationPurchaseFactory.isPurchased(list_.get(0))):
                    commandList.add(gameCommandsFactory.BUY_COMMAND)
            commandList.add(HighScoreCommands.getInstance().DISPLAY)
            try:
                isOverScan = java_predicate(OperatingSystemFactory.getInstance().getOperatingSystemInstance(), "isOverScan")
                if SWTUtil.isSWT:
                    commandList.add(GameInputMappingCanvas.DISPLAY)
                elif not (isOverScan):
                    commandList.add(gameCommandsFactory.DISPLAY_OPTIONS)
                    commandList.add(gameCommandsFactory.DISPLAY_LOAD_FORM)
                    commandList.add(GameInputMappingCanvas.DISPLAY)
            except (Exception, __import__('java.lang', fromlist=['Exception']).Exception) as e:
                pass
            commandList.add(gameCommandsFactory.DISPLAY_ABOUT)
            commandArray = commandList.toArray()
            return commandArray
    

    @java_hints(cmdListener="CommandListener")
    def initCommands(self, cmdListener):
        from ab.javax.microedition.lcdui.Command import Command
        from ab.javax.microedition.lcdui.CommandListener import CommandListener
        from ab.org.allbinary.canvas.CustomGameMenuUtil import CustomGameMenuUtil
        self.removeAllCommands()
        commandArray = self.getCustomCommands()
        size = len(commandArray)
        for index in range(0, size):
            self.addCommand(commandArray[index])
        CustomGameMenuUtil.add(self)
        self.setCommandListener(cmdListener)
    

    # throws Exception
    def initPostPaint(self):
        pass
    

    # throws Exception
    def mediaInit(self):
        from ab.org.allbinary.media.audio.AllBinaryMediaManager import AllBinaryMediaManager
        from ab.org.allbinary.media.audio.EarlySoundsFactory import EarlySoundsFactory
        AllBinaryMediaManager.init(EarlySoundsFactory.getInstance())
    

    @java_hints(item="Item")
    def itemStateChanged(self, item):
        from ab.javax.microedition.lcdui.Item import Item
        from ab.org.allbinary.logic.communication.log.ForcedLogUtil import ForcedLogUtil
        ForcedLogUtil.log(self.commonStrings.NOT_IMPLEMENTED, self)
    

    # throws Exception
    def initMenu(self):
        from ab.org.allbinary.game.displayable.canvas.DemoLimitedCommandTextItemArrayFactory import DemoLimitedCommandTextItemArrayFactory
        from ab.org.allbinary.game.displayable.canvas.CommandFormInputProcessor import CommandFormInputProcessor
        from ab.org.allbinary.graphics.Rectangle import Rectangle
        from ab.org.allbinary.graphics.form.CommandCurrentSelectionFormFactory import CommandCurrentSelectionFormFactory
        from ab.org.allbinary.graphics.form.FormType import FormType
        from ab.org.allbinary.graphics.form.FormTypeFactory import FormTypeFactory
        from ab.org.allbinary.graphics.form.ScrollSelectionForm import ScrollSelectionForm
        from ab.org.allbinary.graphics.form.ScrollSelectionFormNoneFactory import ScrollSelectionFormNoneFactory
        from ab.org.allbinary.graphics.form.item.CommandTextItemArrayFactory import CommandTextItemArrayFactory
        from ab.org.allbinary.graphics.form.item.ABCustomItem import ABCustomItem
        from ab.org.allbinary.logic.communication.log.PreLogUtil import PreLogUtil
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        from ab.org.allbinary.logic.string.StringUtil import StringUtil
        from ab.org.allbinary.util.BasicArrayListD import BasicArrayListD
        self.close()
        commandTextItemArrayFactory = DemoLimitedCommandTextItemArrayFactory.getInstance().getCommandTextItemArrayFactory()
        items = commandTextItemArrayFactory.getInstance(self.getCommandStack(), self.basicColorFactory.BLACK, self.basicColorFactory.WHITE)
        formType = FormTypeFactory.getInstance().getFormType()
        rectangle = self.formUtil.createFormRectangle()
        PreLogUtil.put(unicode(StringMaker().append(self.commonLabels.START_LABEL).append(unicode(self.displayInfo))), self, "initMenu")
        scrollSelectionForm = CommandCurrentSelectionFormFactory.getInstance(StringUtil.getInstance().EMPTY_STRING, items, rectangle, formType, 15, True, self.basicColorFactory.BLACK, self.basicColorFactory.WHITE)
        self.setMenuForm(scrollSelectionForm)
        formType2 = FormTypeFactory.getInstance().getFormType()
        rectangle2 = self.formUtil.createFormRectangle()
        scrollSelectionForm.init(rectangle2, formType2)
        if self.getMenuForm() is not ScrollSelectionFormNoneFactory.getInstance():
            self.setMenuInputProcessor(CommandFormInputProcessor(BasicArrayListD(), -1, self, self.getMenuForm()))
        self.open()
    

    def open(self):
        from ab.org.allbinary.game.input.event.GameKeyEventHandler import GameKeyEventHandler
        from ab.org.allbinary.input.motion.gesture.observer.BasicMotionGesturesHandler import BasicMotionGesturesHandler
        BasicMotionGesturesHandler.getInstance().addListenerInterface(self.getMenuInputProcessor())
        GameKeyEventHandler.getInstance().addListener(self.getMenuInputProcessor())
    

    def close(self):
        from ab.org.allbinary.game.input.event.GameKeyEventHandler import GameKeyEventHandler
        from ab.org.allbinary.input.motion.gesture.observer.BasicMotionGesturesHandler import BasicMotionGesturesHandler
        BasicMotionGesturesHandler.getInstance().removeListener(self.getMenuInputProcessor())
        GameKeyEventHandler.getInstance().removeListener(self.getMenuInputProcessor())
    

    def getSourceId(self):
        return DemoCanvas.id
    

    @java_hints(keyCode="int")
    def keyPressed(self, keyCode):
        self.keyPressedByDevice(keyCode, 0)
    

    @java_hints(keyCode="int")
    def keyReleased(self, keyCode):
        self.keyReleasedByDevice(keyCode, 0)
    

    @java_hints(keyCode="int")
    def keyRepeated(self, keyCode):
        self.keyRepeatedByDevice(keyCode, 0)
    

    @java_hints(keyCode="int", deviceId="int")
    def keyPressedByDevice(self, keyCode, deviceId):
        self.addGameKeyEvent(keyCode, False)
    

    @java_hints(keyCode="int", deviceId="int")
    def keyReleasedByDevice(self, keyCode, deviceId):
        self.removeGameKeyEvent(keyCode, False)
    

    @java_hints(keyCode="int", deviceId="int")
    def keyRepeatedByDevice(self, keyCode, deviceId):
        if self.isSingleKeyRepeatableProcessing:
            self.addGameKeyEvent(keyCode, True)
    

    @java_hints(keyCode="int", repeated="bool")
    def addGameKeyEvent(self, keyCode, repeated):
        from ab.org.allbinary.game.input.GameKey import GameKey
        from ab.org.allbinary.game.input.event.DownGameKeyEventHandler import DownGameKeyEventHandler
        from ab.org.allbinary.game.input.event.GameKeyEvent import GameKeyEvent
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        try:
            gameKey = self.inputToGameKeyMapping.getInstanceForCanvas(self, keyCode)
            if gameKey is not self.NONE:
                gameKeyEvent = self.gameKeyEventFactory.getInstanceForInput(self, gameKey)
                DownGameKeyEventHandler.getInstance().fireEvent(gameKeyEvent)
            else:
                if self.lastKeyNotMapped != keyCode:
                    self.lastKeyNotMapped = keyCode
                    self.logUtil.putF(unicode(StringMaker().append(self.gameInputStrings.NO_KEY).appendint(keyCode)), self, self.gameInputStrings.ADD_KEY_EVENT)
        except (Exception, __import__('java.lang', fromlist=['Exception']).Exception) as e:
            self.logUtil.put("Key Event Error", self, self.gameInputStrings.ADD_KEY_EVENT, e)
    

    @java_hints(keyCode="int", repeated="bool")
    def removeGameKeyEvent(self, keyCode, repeated):
        from ab.org.allbinary.game.input.GameKey import GameKey
        from ab.org.allbinary.game.input.event.GameKeyEvent import GameKeyEvent
        from ab.org.allbinary.game.input.event.UpGameKeyEventHandler import UpGameKeyEventHandler
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        try:
            gameKey = self.inputToGameKeyMapping.getInstanceForCanvas(self, keyCode)
            if gameKey is not self.NONE:
                gameKeyEvent = self.gameKeyEventFactory.getInstanceForInput(self, gameKey)
                UpGameKeyEventHandler.getInstance().fireEvent(gameKeyEvent)
            else:
                self.logUtil.putF(unicode(StringMaker().append(self.gameInputStrings.NO_KEY).appendint(keyCode)), self, self.gameInputStrings.REMOVE_KEY_EVENT)
        except (Exception, __import__('java.lang', fromlist=['Exception']).Exception) as e:
            self.logUtil.put("Key Event Error", self, self.gameInputStrings.REMOVE_KEY_EVENT, e)
    

    def pause(self):
        from ab.org.allbinary.game.displayable.canvas.NullWaitGameRunnable import NullWaitGameRunnable
        with java_monitor(self.lockObject):
            self.close()
            self.setPaused(True)
            self.gameRunnable = NullWaitGameRunnable.getInstance()
            self.gameCanvas.pause()
    

    def unPause(self):
        with java_monitor(self.lockObject):
            self.open()
            self.gameCanvas.unPause()
            self.gameRunnable = self.gameCanvas.gameRunnable
            self.setPaused(False)
    

    def isPausable(self):
        from ab.org.allbinary.game.displayable.canvas.NullWaitGameRunnable import NullWaitGameRunnable
        from ab.org.allbinary.graphics.opengles.CurrentDisplayableFactory import CurrentDisplayableFactory
        if CurrentDisplayableFactory.getInstance().getUsedRunnable() is NullWaitGameRunnable.getInstance():
            return True
        else:
            return False
    

    def isGameOver(self):
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        self.logUtil.putF(unicode(StringMaker().append(self.commonStrings.NOT_IMPLEMENTED).append(" since not a game")), self, "isGameOver")
        return False
    

    # throws Exception
    @java_hints(hashtable="ABHashtable[object, object]")
    def setLoadStateHashtable(self, hashtable):
        from ab.org.allbinary.util.ABHashtable import ABHashtable
        self.logUtil.putF("Trying to continue a demo lol - only continue a game canvas not the demo", self, "setLoadStateHashtable")
    

    # throws Exception
    def getLoadStateHashtable(self):
        from ab.org.allbinary.util.ABHashtable import ABHashtable
        self.logUtil.putF("Trying to continue a demo lol - only continue a game canvas not the demo", self, "getLoadStateHashtable")
        return self.stdUtil.NULL_TABLE
    

    # throws Exception
    def getCurrentStateHashtable(self):
        from ab.org.allbinary.util.ABHashtable import ABHashtable
        self.logUtil.putF("Trying to save the AI lol", self, "getCurrentStateHashtable")
        return self.stdUtil.NULL_TABLE
    

    @java_hints(isNotUsed="bool")
    def setHighScoreSubmitted(self, isNotUsed):
        pass
    

    @java_hints(graphics="Graphics")
    def paint(self, graphics):
        from ab.javax.microedition.lcdui.Graphics import Graphics
        self.paintableInterface.paint(graphics)
        self.paintedSpecialAnimationInterface.paintXY(graphics, 0, 0)
        self.highScoresPaintable.paint(graphics)
        self.getBasicGameDemoPaintable().paint(graphics)
        self.overlayPaintable.paint(graphics)
        self.fullscreenPaintable.paint(graphics)
        self.progressPaintable.paint(graphics)
    

    @java_hints(graphics="Graphics")
    def paintThreed(self, graphics):
        from ab.javax.microedition.lcdui.Graphics import Graphics
        self.paintableInterface.paintThreed(graphics)
        self.paintedSpecialAnimationInterface.paintThreedXYZ(graphics, 0, 0, 0)
    

    def processGameOver(self):
        with java_monitor(self.lockObject):
            self.logUtil.putF("Not Implemented since not a game", self, "setGameOver")
    

    def demoStateChange(self):
        from ab.org.allbinary.game.score.HighScores import HighScores
        from ab.org.allbinary.game.score.NullHighScoresSingletonFactory import NullHighScoresSingletonFactory
        newState = (_jw if [_jw for _jw in (self.state + 1,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000)
        if newState > 2:
            newState = 0
        elif newState == 2:
            if not (java_predicate(self.highScoresHelper, "isAnyHighScores")):
                newState = 0
            else:
                highScores = self.highScoresHelper.getNextHighScores()
                if highScores is NullHighScoresSingletonFactory.getInstance():
                    newState = 0
                else:
                    self.getRealHighScoresPaintable().setHighScores(highScores)
        self.setState(newState)
        self.updateDemoState()
    

    def updateDemoState(self):
        from ab.org.allbinary.animation.special.SpecialAnimation import SpecialAnimation
        from ab.org.allbinary.game.GameAdState import GameAdState
        from ab.org.allbinary.graphics.paint.NullPaintable import NullPaintable
        from ab.org.allbinary.logic.communication.log.PreLogUtil import PreLogUtil
        from ab.org.allbinary.logic.math.SmallIntegerSingletonFactory import SmallIntegerSingletonFactory
        PreLogUtil.put(unicode(SmallIntegerSingletonFactory.getInstance().createInstance(self.state)), self, self.SET_STATE)
        self.getBasicGameDemoPaintable().setState(self.state)
        if self.state == 0:
            self.highScoresPaintable = NullPaintable.getInstance()
            self.paintedSpecialAnimationInterface = self.getSpecialAnimationInterface()
            if not (java_predicate(self.demoGameRunnable, "isRunning")) and java_predicate(self.gameCanvas, "isInitialized"):
                self.getSpecialAnimationInterface().reset()
        elif self.state == 1:
            self.paintedSpecialAnimationInterface = SpecialAnimation.getInstance()
        elif self.state == 2:
            self.highScoresPaintable = self.getRealHighScoresPaintable()
        gameAdState = self.gameAdStateFactory.getCurrentInstance()
        gameAdState.processPageAdState()
    

    # throws Exception
    def getNextRandom(self):
        raise Exception(self.commonStrings.NOT_IMPLEMENTED)
    

    # throws Exception
    @java_hints(randomValue="int")
    def createGameLayerManager(self, randomValue):
        from ab.org.allbinary.game.layer.AllBinaryGameLayerManager import AllBinaryGameLayerManager
        raise Exception(self.commonStrings.NOT_IMPLEMENTED)
    

    # throws Exception
    @java_hints(randomLevel="int")
    def createRunnable(self, randomLevel):
        raise Exception(self.commonStrings.NOT_IMPLEMENTED)
    

    # throws Exception
    def create(self):
        from ab.org.allbinary.game.GameInfo import GameInfo
        from ab.org.allbinary.graphics.paint.NullPaintable import NullPaintable
        from ab.org.allbinary.logic.communication.log.PreLogUtil import PreLogUtil
        PreLogUtil.put(self.commonStrings.START, self, "create")
        self.highScoresPaintable = NullPaintable.getInstance()
        randomLevel = self.getNextRandom()
        self.gameCanvas = self.createRunnable(randomLevel)
        self.basicColor = self.gameCanvas.getLayerManager().getForegroundBasicColor()
        self.getRealHighScoresPaintable().setBasicColorP(self.basicColor)
        self.gameCanvas.setGameCanvasStartListener(self)
        gameInfo = self.gameCanvas.getLayerManager().getGameInfo()
        self.getHighScoresFactoryInterface().fetchHighScores(gameInfo, self.highScoresHelper)
    

    # throws Exception
    def start(self):
        from ab.org.allbinary.game.displayable.canvas.NullWaitGameRunnable import NullWaitGameRunnable
        from ab.org.allbinary.logic.communication.log.PreLogUtil import PreLogUtil
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        gameCanvas = self.gameCanvas
        PreLogUtil.put(unicode(StringMaker().append("Game Thread in DemoCanvas: ").append(self.stringUtil.toString(gameCanvas))), self, self.commonStrings.START)
        self.canvasThread = self.threadFactoryUtil.getInstanceGameCanvasRunnable(gameCanvas)
        self.gameCanvas.setThread(self.canvasThread)
        self.threadFactoryUtil.start(self.canvasThread)
        if self.getWait() == NullWaitGameRunnable.getInstance().WAIT:
            self.setWait(self.getTempWait())
    

    def preDemoProcess(self):
        from ab.org.allbinary.game.displayable.canvas.NullGameCanvas import NullGameCanvas
        from ab.org.allbinary.media.audio.AllBinaryMediaManager import AllBinaryMediaManager
        from ab.org.allbinary.media.audio.PrimaryPlayerQueueFactory import PrimaryPlayerQueueFactory
        from ab.org.allbinary.media.audio.SecondaryPlayerQueueFactory import SecondaryPlayerQueueFactory
        if not (java_predicate(self.gameCanvas, "isInitialized")) or self.gameCanvas.getTitle() == NullGameCanvas.NO_GAME:
            if AllBinaryMediaManager.update():
                if not (PrimaryPlayerQueueFactory.getInstance().process()):
                    SecondaryPlayerQueueFactory.getInstance().process()
        self.overlayPaintable.update()
    

    # throws Exception
    def process(self):
        from ab.org.allbinary.game.displayable.canvas.NullGameCanvas import NullGameCanvas
        from ab.org.allbinary.game.displayable.canvas.NullGameCanvas import NullGameCanvas
        from ab.org.allbinary.animation.IndexedAnimationBehavior import IndexedAnimationBehavior
        from ab.org.allbinary.game.GameInfo import GameInfo
        from ab.org.allbinary.game.midlet.DemoGameMidlet import DemoGameMidlet
        java_super_call(super(DemoCanvas, self), "process")
        self.getMenuInputProcessor().processInputList()
        self.preDemoProcess()
        if self.state == 0:
            indexedAnimationBehavior = (self.getSpecialAnimationInterface().getAnimationBehavior())
            if indexedAnimationBehavior.loopIndex < 1:
                self.timeDelayHelper.setStartTimeTNT()
            demoGameMidlet = self.getCustomCommandListener()
            if self.gameCanvas is not NullGameCanvas.getInstance() and java_predicate(self.gameCanvas, "isGameOver"):
                self.stopGameDemo()
                randomLevel = self.getNextRandom()
                gameInfo = self.gameCanvas.getLayerManager().getGameInfo()
                gameInfo.setCurrentLevel(randomLevel)
                self.gameCanvas.setGameOver(False)
                self.start()
            elif self.gameCanvas is NullGameCanvas.getInstance() and java_predicate(demoGameMidlet, "isReady"):
                if not (java_predicate(self.demoGameRunnable, "isRunning")):
                    self.startDemoGame()
                    self.demoGameRunnable.setRunning(True)
                    thread = self.threadFactoryUtil.getInstanceForRunnable(self.demoGameRunnable)
                    self.demoGameRunnable.setThread(thread)
                    self.threadFactoryUtil.start(thread)
    

    # throws Exception
    def startDemoGame(self):
        from ab.org.allbinary.game.displayable.canvas.DemoCanvasProgressUtil import DemoCanvasProgressUtil
        DemoCanvasProgressUtil.showProgress(self)
    

    # throws Exception
    def stopGameDemo(self):
        from ab.org.allbinary.game.displayable.canvas.NullGameCanvas import NullGameCanvas
        from ab.org.allbinary.thread.ThreadUtil import ThreadUtil
        if self.gameCanvas is not NullGameCanvas.getInstance():
            self.logUtil.putF("Set Running False", self, "stopGameDemo")
            self.gameCanvas.setRunning(False)
        ThreadUtil.getInstance().join(self.canvasThread)
    

    def showGamePaintable(self):
        from ab.org.allbinary.game.displayable.canvas.NullGameCanvas import NullGameCanvas
        from ab.org.allbinary.game.displayable.canvas.NullGameCanvas import NullGameCanvas
        from ab.org.allbinary.game.displayable.canvas.NullWaitGameRunnable import NullWaitGameRunnable
        from ab.org.allbinary.J2MEUtil import J2MEUtil
        from ab.org.allbinary.game.layer.SWTUtil import SWTUtil
        from ab.org.allbinary.logic.communication.log.PreLogUtil import PreLogUtil
        METHOD_NAME = "showGamePaintable"
        PreLogUtil.put(self.commonStrings.START, self, METHOD_NAME)
        isDefault = java_predicate(J2MEUtil, "isHTML")
        if self.gameCanvas is not NullGameCanvas.getInstance() and (java_predicate(self.gameCanvas, "isRunning") or isDefault or SWTUtil.isSWT) and not (self.gameCanvas.getType() == NullGameCanvas.TYPE):
            self.gameRunnable = self.gameCanvas.gameRunnable
            PreLogUtil.put("Showing Game", self, METHOD_NAME)
            self.setPaintableInterface(self.gameCanvas)
        else:
            self.gameRunnable = NullWaitGameRunnable.getInstance()
            PreLogUtil.put("Not Showing Game", self, METHOD_NAME)
            self.setPaintableInterface(self.getDefaultPaintableInterface())
    

    def isReadyForStateChange(self):
        return not (java_predicate(self.demoGameRunnable, "isRunning")) and java_predicate(self.gameCanvas, "isInitialized")
    

    # throws Exception
    def processGame(self):
        self.gameRunnable.run()
        if not (java_predicate(self.specialAnimationInterface, "isComplete")) and java_predicate(self, "isReadyForStateChange"):
            self.specialAnimationInterface.nextFrame()
        if java_predicate(self.timeDelayHelper, "isTimeTNT") and java_predicate(self, "isReadyForStateChange"):
            self.demoStateChange()
        else:
            self.process()
    

    def run(self):
        from ab.org.allbinary.game.displayable.canvas.NullGameCanvas import NullGameCanvas
        from ab.org.allbinary.game.displayable.canvas.DemoGameRunnable import DemoGameRunnable
        from ab.org.allbinary.game.displayable.canvas.DemoGameRunnable import DemoGameRunnable
        from ab.org.allbinary.J2MEUtil import J2MEUtil
        from ab.org.allbinary.game.configuration.feature.Features import Features
        from ab.org.allbinary.game.configuration.feature.MainFeatureFactory import MainFeatureFactory
        from ab.org.allbinary.graphics.canvas.transition.progress.ProgressCanvas import ProgressCanvas
        from ab.org.allbinary.graphics.canvas.transition.progress.ProgressCanvasFactory import ProgressCanvasFactory
        from ab.org.allbinary.graphics.opengles.CurrentDisplayableFactory import CurrentDisplayableFactory
        from ab.org.allbinary.graphics.opengles.OpenGLFeatureFactory import OpenGLFeatureFactory
        from ab.org.allbinary.graphics.opengles.OpenGLThreadUtil import OpenGLThreadUtil
        self.logUtil.putF(self.commonStrings.START_RUNNABLE, self, self.commonStrings.RUN)
        try:
            progressCanvas = ProgressCanvasFactory.getInstance()
            features = Features.getInstance()
            openGLFeatureFactory = OpenGLFeatureFactory.getInstance()
            progressCanvas.addNormalPortion(50, "Demo Thread")
            self.setCurrentThread()
            self.setRunning(True)
            if features.isFeature(MainFeatureFactory.getInstance().LOAD_ONDEMAND):
                progressCanvas.end()
            else:
                progressCanvas.addNormalPortion(50, "Demo Thread Running")
            self.fullScreenUtil.initOnRun(self, self.getCustomCommandListener())
            self.initMenu()
            self.initPostPaint()
            self.updateDemoState()
            if features.isDefault(openGLFeatureFactory.OPENGL_AS_GAME_THREAD):
                while self.gameCanvas is NullGameCanvas.getInstance() or not (java_predicate(self.gameCanvas, "isInitialized")):
                    self.loopTimeHelper.setStartTimeTNT()
                    self.processGame()
                    self.processLoopSleep()
                demoGameRunnable = DemoGameRunnable(self)
                currentDisplayableFactory = CurrentDisplayableFactory.getInstance()
                currentDisplayableFactory.setRunnable(demoGameRunnable)
                currentDisplayableFactory.setMyCanvas(self)
                OpenGLThreadUtil.getInstance().onResume()
            if features.isDefault(openGLFeatureFactory.OPENGL_AS_GAME_THREAD) or java_predicate(J2MEUtil, "isHTML"):
                demoGameRunnable = DemoGameRunnable(self)
                currentDisplayableFactory = CurrentDisplayableFactory.getInstance()
                currentDisplayableFactory.setRunnable(demoGameRunnable)
                currentDisplayableFactory.setMyCanvas(self)
            else:
                self.runCanvasLoop()
        except (Exception, __import__('java.lang', fromlist=['Exception']).Exception) as e:
            self.logUtil.put(self.commonStrings.EXCEPTION, self, self.commonStrings.RUN, e)
        self.logUtil.putF(self.commonStrings.END_RUNNABLE, self, self.commonStrings.RUN)
    

    # throws Exception
    def runCanvasLoop(self):
        while java_predicate(self, "isRunning"):
            self.run3()
        self.end()
    

    # throws Exception
    def run3(self):
        self.loopTimeHelper.setStartTimeTNT()
        self.processGame()
        self.processLoopSleep()
    

    @java_hints(running="bool")
    def setRunning(self, running):
        from ab.org.allbinary.J2MEUtil import J2MEUtil
        from ab.org.allbinary.game.configuration.feature.Features import Features
        from ab.org.allbinary.game.layer.SWTUtil import SWTUtil
        from ab.org.allbinary.graphics.opengles.CurrentDisplayableFactory import CurrentDisplayableFactory
        from ab.org.allbinary.graphics.opengles.OpenGLFeatureFactory import OpenGLFeatureFactory
        if running:
            with java_monitor(self):
                self.demoEnded = False
        java_super_call(super(DemoCanvas, self), "setRunning", running)
        try:
            features = Features.getInstance()
            openGLFeatureFactory = OpenGLFeatureFactory.getInstance()
            if running:
                pass
            else:
                if (features.isDefault(openGLFeatureFactory.OPENGL) or java_predicate(J2MEUtil, "isHTML")) or SWTUtil.isSWT:
                    currentDisplayableFactory = CurrentDisplayableFactory.getInstance()
                    currentDisplayableFactory.clearRunnable()
                    self.end()
        except (Exception, __import__('java.lang', fromlist=['Exception']).Exception) as e:
            self.logUtil.put(self.commonStrings.EXCEPTION, self, self.SET_RUNNING, e)
    

    # throws Exception
    def end(self):
        from ab.org.allbinary.game.configuration.feature.Features import Features
        from ab.org.allbinary.game.configuration.feature.MainFeatureFactory import MainFeatureFactory
        from ab.org.allbinary.graphics.canvas.transition.progress.ProgressCanvas import ProgressCanvas
        from ab.org.allbinary.graphics.canvas.transition.progress.ProgressCanvasFactory import ProgressCanvasFactory
        from ab.org.allbinary.graphics.displayable.event.DisplayChangeEventHandler import DisplayChangeEventHandler
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        from ab.org.allbinary.string.CommonSeps import CommonSeps
        with java_monitor(self):
            if self.demoEnded:
                return
            self.demoEnded = True
        progressCanvas = ProgressCanvasFactory.getInstance()
        features = Features.getInstance()
        self.baseGameStatistics.add(unicode(StringMaker().append(DemoCanvas.BOT_GAME_STATS).append(unicode(self.baseGameStatistics)).append(CommonSeps.getInstance().NEW_LINE)))
        self.baseGameStatistics.init()
        if features.isFeature(MainFeatureFactory.getInstance().LOAD_ONDEMAND):
            progressCanvas.start()
        self.logUtil.putF("Demo End", self, self.commonStrings.RUN)
        self.close()
        DisplayChangeEventHandler.getInstance().removeListener(self)
        self.stopGameDemo()
    

    @java_hints(gameState="GameState")
    def setGameState(self, gameState):
        from ab.org.allbinary.game.state.GameState import GameState
        pass
    

    def getGameState(self):
        from ab.org.allbinary.game.state.GameState import GameState
        return self.gameStateFactory.PLAYING_GAME_STATE
    

    def getGameCanvasRunnableInterface(self):
        return self.gameCanvas
    

    def isDemoLoading(self):
        from ab.org.allbinary.game.displayable.canvas.NullGameCanvas import NullGameCanvas
        gameCanvas = self.gameCanvas
        if gameCanvas is NullGameCanvas.getInstance():
            return True
        elif java_predicate(gameCanvas, "isInitialized"):
            return False
        return True
    

    def getState(self):
        return self.state
    

    @java_hints(state="int")
    def setState(self, state):
        self.state = state
    

    def isHighScoreSubmitted(self):
        self.logUtil.putF("Wow the AI got a high score!", self, "isHighScoreSubmitted")
        return False
    

    def getRealHighScoresPaintable(self):
        from ab.org.allbinary.game.score.HighScoresPaintable import HighScoresPaintable
        return self.realHighScoresPaintable
    

    @java_hints(specialAnimationInterface="SpecialAnimation")
    def setSpecialAnimationInterface(self, specialAnimationInterface):
        from ab.org.allbinary.animation.special.SpecialAnimation import SpecialAnimation
        specialAnimationInterface.setFrame(0)
        self.specialAnimationInterface = specialAnimationInterface
    

    def getSpecialAnimationInterface(self):
        from ab.org.allbinary.animation.special.SpecialAnimation import SpecialAnimation
        return self.specialAnimationInterface
    

    @java_hints(paintableInterface="PaintableInterface")
    def setPaintableInterface(self, paintableInterface):
        from ab.org.allbinary.graphics.paint.PaintableInterface import PaintableInterface
        self.paintableInterface = paintableInterface
    

    def getPaintableInterface(self):
        from ab.org.allbinary.graphics.paint.PaintableInterface import PaintableInterface
        return self.paintableInterface
    

    @java_hints(defaultPaintableInterface="Paintable")
    def setDefaultPaintableInterface(self, defaultPaintableInterface):
        from ab.org.allbinary.graphics.paint.Paintable import Paintable
        self.defaultPaintableInterface = defaultPaintableInterface
    

    def getDefaultPaintableInterface(self):
        from ab.org.allbinary.graphics.paint.Paintable import Paintable
        return self.defaultPaintableInterface
    

    def getHighScoresFactoryInterface(self):
        from ab.org.allbinary.game.score.HighScoresFactoryInterface import HighScoresFactoryInterface
        return self.highScoresFactoryInterface
    

    @java_hints(menuInputProcessor="BasicMenuInputProcessor")
    def setMenuInputProcessor(self, menuInputProcessor):
        self.menuInputProcessor = menuInputProcessor
    

    def getMenuInputProcessor(self):
        return self.menuInputProcessor
    

    def getMenuForm(self):
        from ab.org.allbinary.graphics.form.ScrollSelectionForm import ScrollSelectionForm
        return self.menuForm
    

    @java_hints(menuForm="ScrollSelectionForm")
    def setMenuForm(self, menuForm):
        from ab.org.allbinary.graphics.form.ScrollSelectionForm import ScrollSelectionForm
        self.menuForm = menuForm
    

    def isInitialized(self):
        return self.initialized
    

    def getOverlayPaintable(self):
        from ab.org.allbinary.graphics.paint.Paintable import Paintable
        return self.overlayPaintable
    

    @java_hints(basicGameDemoPaintable="StatePaintable")
    def setBasicGameDemoPaintable(self, basicGameDemoPaintable):
        from ab.org.allbinary.graphics.paint.StatePaintable import StatePaintable
        self.basicGameDemoPaintable = basicGameDemoPaintable
    

    def getBasicGameDemoPaintable(self):
        from ab.org.allbinary.graphics.paint.StatePaintable import StatePaintable
        return self.basicGameDemoPaintable
    

    @java_hints(tempWait="int")
    def setTempWait(self, tempWait):
        self.tempWait = tempWait
    

    def getTempWait(self):
        return self.tempWait
    

    def isSingleThread(self):
        from ab.org.allbinary.game.layer.SWTUtil import SWTUtil
        from ab.org.allbinary.graphics.opengles.OpenGLFeatureUtil import OpenGLFeatureUtil
        return java_predicate(OpenGLFeatureUtil.getInstance(), "isAnyThreed") or SWTUtil.isSWT
    

    def isRunningInAnotherThread(self):
        from ab.org.allbinary.game.configuration.feature.Features import Features
        from ab.org.allbinary.graphics.opengles.OpenGLFeatureFactory import OpenGLFeatureFactory
        features = Features.getInstance()
        openGLFeatureFactory = OpenGLFeatureFactory.getInstance()
        if features.isDefault(openGLFeatureFactory.OPENGL_AS_GAME_THREAD):
            return True
        else:
            return java_predicate(self, "isRunning")
    

    def getGameInitializationInterfaceFactoryInterface(self):
        from ab.org.allbinary.game.init.BasicBuildGameInitializerFactory import BasicBuildGameInitializerFactory
        return self.gameInitializationInterfaceFactoryInterface
    

    def getType(self):
        return DemoCanvas.TYPE
    

    def getTitle(self):
        return java_super_call(super(DemoCanvas, self), "getTitle")
    

    def isPaused(self):
        return java_super_call(super(DemoCanvas, self), "isPaused")
# from javax.microedition.lcdui.Command import Command
# from javax.microedition.lcdui.CommandListener import CommandListener
# from javax.microedition.lcdui.Graphics import Graphics
# from javax.microedition.lcdui.Item import Item
# from org.allbinary.J2MEUtil import J2MEUtil
# from org.allbinary.animation.Animation import Animation
# from org.allbinary.animation.IndexedAnimationBehavior import IndexedAnimationBehavior
# from org.allbinary.animation.special.SpecialAnimation import SpecialAnimation
# from org.allbinary.business.advertisement.GameAdStateFactory import GameAdStateFactory
# from org.allbinary.canvas.BaseGameStatistics import BaseGameStatistics
# from org.allbinary.canvas.CustomGameMenuUtil import CustomGameMenuUtil
# from org.allbinary.canvas.FullScreenUtil import FullScreenUtil
# from org.allbinary.canvas.GameStatisticsFactory import GameStatisticsFactory
# from org.allbinary.game.GameAdState import GameAdState
# from org.allbinary.game.GameInfo import GameInfo
# from org.allbinary.game.commands.GameCommandsFactory import GameCommandsFactory
# from org.allbinary.game.configuration.event.ChangedGameFeatureListener import ChangedGameFeatureListener
# from org.allbinary.game.configuration.feature.Features import Features
# from org.allbinary.game.configuration.feature.GameFeatureFactory import GameFeatureFactory
# from org.allbinary.game.configuration.feature.InputFeatureFactory import InputFeatureFactory
# from org.allbinary.game.configuration.feature.MainFeatureFactory import MainFeatureFactory
# from org.allbinary.game.init.BasicBuildGameInitializerFactory import BasicBuildGameInitializerFactory
# from org.allbinary.game.init.GameInitializationUtil import GameInitializationUtil
# from org.allbinary.game.input.GameInputStrings import GameInputStrings
# from org.allbinary.game.input.GameKey import GameKey
# from org.allbinary.game.input.GameKeyFactory import GameKeyFactory
# from org.allbinary.game.input.PlatformInputMappingFactory import PlatformInputMappingFactory
# from org.allbinary.game.input.event.DownGameKeyEventHandler import DownGameKeyEventHandler
# from org.allbinary.game.input.event.GameKeyEvent import GameKeyEvent
# from org.allbinary.game.input.event.GameKeyEventFactory import GameKeyEventFactory
# from org.allbinary.game.input.event.GameKeyEventHandler import GameKeyEventHandler
# from org.allbinary.game.input.event.UpGameKeyEventHandler import UpGameKeyEventHandler
# from org.allbinary.game.input.mapping.InputToGameKeyMapping import InputToGameKeyMapping
# from org.allbinary.game.layer.AllBinaryGameLayerManager import AllBinaryGameLayerManager
# from org.allbinary.game.layer.SWTUtil import SWTUtil
# from org.allbinary.game.midlet.DemoGameMidlet import DemoGameMidlet
# from org.allbinary.game.score.HighScoreCommands import HighScoreCommands
# from org.allbinary.game.score.HighScores import HighScores
# from org.allbinary.game.score.HighScoresFactoryInterface import HighScoresFactoryInterface
# from org.allbinary.game.score.HighScoresHelper import HighScoresHelper
# from org.allbinary.game.score.HighScoresHelperBase import HighScoresHelperBase
# from org.allbinary.game.score.HighScoresPaintable import HighScoresPaintable
# from org.allbinary.game.score.NullHighScoresSingletonFactory import NullHighScoresSingletonFactory
# from org.allbinary.game.state.GameState import GameState
# from org.allbinary.game.state.GameStateFactory import GameStateFactory
# from org.allbinary.graphics.Rectangle import Rectangle
# from org.allbinary.graphics.ResizableListenerHandler import ResizableListenerHandler
# from org.allbinary.graphics.canvas.transition.progress.ProgressCanvas import ProgressCanvas
# from org.allbinary.graphics.canvas.transition.progress.ProgressCanvasFactory import ProgressCanvasFactory
# from org.allbinary.graphics.color.BasicColor import BasicColor
# from org.allbinary.graphics.color.BasicColorFactory import BasicColorFactory
# from org.allbinary.graphics.displayable.command.MyCommandsFactory import MyCommandsFactory
# from org.allbinary.graphics.displayable.event.DisplayChangeEvent import DisplayChangeEvent
# from org.allbinary.graphics.displayable.event.DisplayChangeEventHandler import DisplayChangeEventHandler
# from org.allbinary.graphics.displayable.screen.FullScreenPaintableFactory import FullScreenPaintableFactory
# from org.allbinary.graphics.form.CommandCurrentSelectionFormFactory import CommandCurrentSelectionFormFactory
# from org.allbinary.graphics.form.FormType import FormType
# from org.allbinary.graphics.form.FormTypeFactory import FormTypeFactory
# from org.allbinary.graphics.form.ScrollSelectionForm import ScrollSelectionForm
# from org.allbinary.graphics.form.ScrollSelectionFormNoneFactory import ScrollSelectionFormNoneFactory
# from org.allbinary.graphics.form.item.CommandTextItemArrayFactory import CommandTextItemArrayFactory
# from org.allbinary.graphics.form.item.ABCustomItem import ABCustomItem
# from org.allbinary.graphics.opengles.CurrentDisplayableFactory import CurrentDisplayableFactory
# from org.allbinary.graphics.opengles.OpenGLFeatureFactory import OpenGLFeatureFactory
# from org.allbinary.graphics.opengles.OpenGLFeatureUtil import OpenGLFeatureUtil
# from org.allbinary.graphics.opengles.OpenGLThreadUtil import OpenGLThreadUtil
# from org.allbinary.graphics.paint.InitUpdatePaintable import InitUpdatePaintable
# from org.allbinary.graphics.paint.NullPaintable import NullPaintable
# from org.allbinary.graphics.paint.Paintable import Paintable
# from org.allbinary.graphics.paint.PaintableInterface import PaintableInterface
# from org.allbinary.graphics.paint.StatePaintable import StatePaintable
# from org.allbinary.graphics.paint.StatePaintableFactory import StatePaintableFactory
# from org.allbinary.input.motion.gesture.observer.BasicMotionGesturesHandler import BasicMotionGesturesHandler
# from org.allbinary.logic.communication.log.ForcedLogUtil import ForcedLogUtil
# from org.allbinary.logic.communication.log.PreLogUtil import PreLogUtil
# from org.allbinary.logic.math.SmallIntegerSingletonFactory import SmallIntegerSingletonFactory
# from org.allbinary.logic.string.StringMaker import StringMaker
# from org.allbinary.logic.string.StringUtil import StringUtil
# from org.allbinary.logic.system.os.OperatingSystemFactory import OperatingSystemFactory
# from org.allbinary.logic.system.security.licensing.AbeClientInformationInterface import AbeClientInformationInterface
# from org.allbinary.logic.system.security.licensing.InApplicationPurchaseFactory import InApplicationPurchaseFactory
# from org.allbinary.logic.system.security.licensing.LockableFeature import LockableFeature
# from org.allbinary.logic.system.security.licensing.LockableFeatureFactory import LockableFeatureFactory
# from org.allbinary.logic.util.event.AllBinaryEventObject import AllBinaryEventObject
# from org.allbinary.logic.util.event.EventStrings import EventStrings
# from org.allbinary.media.audio.AllBinaryMediaManager import AllBinaryMediaManager
# from org.allbinary.media.audio.EarlySoundsFactory import EarlySoundsFactory
# from org.allbinary.media.audio.PrimaryPlayerQueueFactory import PrimaryPlayerQueueFactory
# from org.allbinary.media.audio.SecondaryPlayerQueueFactory import SecondaryPlayerQueueFactory
# from org.allbinary.string.CommonSeps import CommonSeps
# from org.allbinary.thread.NullThread import NullThread
# from org.allbinary.thread.ThreadFactoryUtil import ThreadFactoryUtil
# from org.allbinary.thread.ThreadUtil import ThreadUtil
# from org.allbinary.time.TimeDelayHelper import TimeDelayHelper
# from org.allbinary.util.ABHashtable import ABHashtable
# from org.allbinary.util.BasicArrayList import BasicArrayList
# from org.allbinary.util.BasicArrayListD import BasicArrayListD
from ab.org.allbinary.game.displayable.canvas.FormUtil import FormUtil
from ab.org.allbinary.game.displayable.canvas.NullGameCanvas import NullGameCanvas
from ab.org.allbinary.game.displayable.canvas.NoMenuInputProcessor import NoMenuInputProcessor
from ab.org.allbinary.game.displayable.canvas.NullWaitGameRunnable import NullWaitGameRunnable


