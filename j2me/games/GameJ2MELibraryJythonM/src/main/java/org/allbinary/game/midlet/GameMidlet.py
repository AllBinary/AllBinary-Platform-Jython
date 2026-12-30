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
# package org.allbinary.game.midlet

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
from ab.javax.microedition.lcdui.CommandListener import CommandListener
from ab.org.allbinary.midlet.ProgressMidlet import ProgressMidlet


@java_inherited_overloads
class GameMidlet(object):
    __metaclass__ = __import__("ab.java.lang.JavaRuntimeStatic", fromlist=["java_class_with_bases"]).java_class_with_bases(java_bases(ProgressMidlet, CommandListener))
    _lock = threading.RLock()
    def _java_defaults(self):
        vars(self).setdefault("lockObject", None)
        vars(self).setdefault("enumerationUtil", None)
        vars(self).setdefault("basicColorFactory", None)
        vars(self).setdefault("features", None)
        vars(self).setdefault("midletStrings", None)
        vars(self).setdefault("myCommandsFactory", None)
        vars(self).setdefault("gameStrings", None)
        vars(self).setdefault("gameAdStateFactory", None)
        vars(self).setdefault("gameStateFactory", None)
        vars(self).setdefault("tsUtil", None)
        vars(self).setdefault("DISPLAYABLE", None)
        vars(self).setdefault("COMMAND_NAME", None)
        vars(self).setdefault("NO_COMMAND", None)
        vars(self).setdefault("NO_DISPLAYABLE", None)
        vars(self).setdefault("COMMAND_ACTION", None)
        vars(self).setdefault("PAUSE_APP_BACKGROUND", None)
        vars(self).setdefault("UN_PAUSE_APP_BACKGROUND", None)
        vars(self).setdefault("aboutCommandProcessor", None)
        vars(self).setdefault("webCommandProcessor", None)
        vars(self).setdefault("gameMidletStateFactory", None)
        vars(self).setdefault("gameStartTimeHelper", None)
        vars(self).setdefault("fullScreenUtil", None)
        vars(self).setdefault("debugInterface", None)
        vars(self).setdefault("allbinaryGameCanvasRunnableInterface", None)
        vars(self).setdefault("thread", None)
        vars(self).setdefault("loadGameForm", None)
        vars(self).setdefault("isFullScreen", False)
        vars(self).setdefault("resized", False)
        vars(self).setdefault("startedBefore", False)

    def _init_fields(self):
        from ab.org.allbinary.TsUtil import TsUtil
        from ab.org.allbinary.business.advertisement.GameAdStateFactory import GameAdStateFactory
        from ab.org.allbinary.canvas.FullScreenUtil import FullScreenUtil
        from ab.org.allbinary.game.GameStrings import GameStrings
        from ab.org.allbinary.game.configuration.feature.Features import Features
        from ab.org.allbinary.game.displayable.canvas.NullGameCanvasRunnable import NullGameCanvasRunnable
        from ab.org.allbinary.game.state.GameStateFactory import GameStateFactory
        from ab.org.allbinary.graphics.color.BasicColorFactory import BasicColorFactory
        from ab.org.allbinary.graphics.displayable.command.MyCommandsFactory import MyCommandsFactory
        from ab.org.allbinary.graphics.displayable.screen.AboutCommandProcessor import AboutCommandProcessor
        from ab.org.allbinary.graphics.displayable.screen.WebCommandProcessor import WebCommandProcessor
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        from ab.org.allbinary.midlet.MidletStrings import MidletStrings
        from ab.org.allbinary.thread.NullThread import NullThread
        from ab.org.allbinary.time.TimeDelayHelper import TimeDelayHelper
        from ab.org.allbinary.util.EnumerationUtil import EnumerationUtil
        from ab.org.allbinary.thread.SynchObject import SynchObject
        self.lockObject = SynchObject()
        self.enumerationUtil = EnumerationUtil.getInstance()
        self.basicColorFactory = BasicColorFactory.getInstance()
        self.features = Features.getInstance()
        self.midletStrings = MidletStrings.getInstance()
        self.myCommandsFactory = MyCommandsFactory.getInstance()
        self.gameStrings = GameStrings.getInstance()
        self.gameAdStateFactory = GameAdStateFactory.getInstance()
        self.gameStateFactory = GameStateFactory.getInstance()
        self.tsUtil = TsUtil.getInstance()
        self.DISPLAYABLE = " Displayable: "
        self.COMMAND_NAME = "command Name/Label: "
        self.NO_COMMAND = "No Command"
        self.NO_DISPLAYABLE = "No Displayable"
        self.COMMAND_ACTION = unicode(StringMaker().append("GameMidlet::").append(self.midletStrings.COMMAND_ACTION))
        self.PAUSE_APP_BACKGROUND = "pauseAppBackground"
        self.UN_PAUSE_APP_BACKGROUND = "unPauseAppBackground"
        self.aboutCommandProcessor = AboutCommandProcessor.getInstance()
        self.webCommandProcessor = WebCommandProcessor.getInstance()
        self.gameMidletStateFactory = GameMidletStateFactory.getInstance()
        self.gameStartTimeHelper = TimeDelayHelper(240)
        self.fullScreenUtil = FullScreenUtil.getInstance()
        if "debugInterface" not in vars(self): self.debugInterface = None
        self.allbinaryGameCanvasRunnableInterface = NullGameCanvasRunnable.NULL_GAME_CANVAS_RUNNABLE
        self.thread = NullThread.NULL_THREAD
        if "loadGameForm" not in vars(self): self.loadGameForm = None
        if "isFullScreen" not in vars(self): self.isFullScreen = False
        if "resized" not in vars(self): self.resized = False
        self.startedBefore = False
    

    @java_hints(clientInformationFactory="ClientInformationFactory")
    def __init__(self, clientInformationFactory):
        GameMidlet._java_defaults(self)
        from ab.org.allbinary.debug.DebugFactory import DebugFactory
        from ab.org.allbinary.game.configuration.event.ChangedGameFeatureListener import ChangedGameFeatureListener
        from ab.org.allbinary.game.configuration.event.GameFeatureEventHandler import GameFeatureEventHandler
        from ab.org.allbinary.game.configuration.persistance.GamePersistanceSingleton import GamePersistanceSingleton
        from ab.org.allbinary.graphics.canvas.transition.progress.ProgressCanvas import ProgressCanvas
        from ab.org.allbinary.graphics.canvas.transition.progress.ProgressCanvasFactory import ProgressCanvasFactory
        from ab.org.allbinary.graphics.displayable.screen.CommandForm import CommandForm
        from ab.org.allbinary.logic.math.SmallIntegerSingletonFactory import SmallIntegerSingletonFactory
        from ab.org.allbinary.logic.system.security.licensing.ClientInformationFactory import ClientInformationFactory
        super(GameMidlet, self).__init__(clientInformationFactory)
        GameMidlet._init_fields(self)
        SmallIntegerSingletonFactory.getInstance().initWithRange(0x291, 6)
        self.loadGameForm = CommandForm.getNullCommandForm()
        progressCanvas = ProgressCanvasFactory.getInstance()
        progressCanvas.init(self)
        GameFeatureEventHandler.getInstance().addListenerInterface(ChangedGameFeatureListener.getInstance())
        GamePersistanceSingleton.getInstance().clear()
        self.debugInterface = DebugFactory.getInstance()
        self.init()
    

    def init(self):
        pass
    

    # throws Exception
    def setDemo(self):
        raise Exception(self.commonStrings.NOT_IMPLEMENTED)
    

    # throws Exception
    def createGame(self):
        raise Exception(self.commonStrings.NOT_IMPLEMENTED)
    

    # throws Exception
    def mediaShutdown(self):
        raise Exception(self.commonStrings.NOT_IMPLEMENTED)
    

    def stopAll(self):
        pass
    

    def pauseApp(self):
        from ab.org.allbinary.game.GameAdState import GameAdState
        self.pauseAppBackground(True)
        gameAdState = self.gameAdStateFactory.getCurrentInstance()
        gameAdState.getAdvertisements().stopAll()
    

    @java_hints(background="bool")
    def pauseAppBackground(self, background):
        from ab.org.allbinary.game.displayable.canvas.NullGameCanvasRunnable import NullGameCanvasRunnable
        from ab.org.allbinary.input.AllBinarySensorManager import AllBinarySensorManager
        self.logUtil.putF(self.commonStrings.START, self, self.PAUSE_APP_BACKGROUND)
        if self.allbinaryGameCanvasRunnableInterface is not NullGameCanvasRunnable.NULL_GAME_CANVAS_RUNNABLE:
            self.allbinaryGameCanvasRunnableInterface.pause()
        else:
            self.logUtil.putF("<<<<<< Null", self, self.PAUSE_APP_BACKGROUND)
        AllBinarySensorManager.getInstance().shutdown()
    

    def unPauseApp(self):
        from ab.org.allbinary.game.GameAdState import GameAdState
        self.unPauseAppBackground(True)
        gameAdState = self.gameAdStateFactory.getCurrentInstance()
        gameAdState.getAdvertisements().startAll()
    

    @java_hints(background="bool")
    def unPauseAppBackground(self, background):
        from ab.org.allbinary.game.displayable.canvas.GameCanvasRunnableInterface import GameCanvasRunnableInterface
        from ab.org.allbinary.game.displayable.canvas.NullGameCanvasRunnable import NullGameCanvasRunnable
        from ab.org.allbinary.input.AllBinarySensorManager import AllBinarySensorManager
        self.logUtil.putF(self.commonStrings.START, self, self.UN_PAUSE_APP_BACKGROUND)
        AllBinarySensorManager.getInstance().init()
        gameCanvasRunnableInterface = self.allbinaryGameCanvasRunnableInterface
        if gameCanvasRunnableInterface is not NullGameCanvasRunnable.NULL_GAME_CANVAS_RUNNABLE:
            gameCanvasRunnableInterface.unPause()
        else:
            self.logUtil.putF("<<<<<< Null", self, self.UN_PAUSE_APP_BACKGROUND)
    

    @java_hints(unconditional="bool", isProgress="bool")
    def destroyAppInRunnable(self, unconditional, isProgress):
        from ab.org.allbinary.graphics.canvas.transition.progress.ProgressCanvas import ProgressCanvas
        from ab.org.allbinary.graphics.canvas.transition.progress.ProgressCanvasFactory import ProgressCanvasFactory
        progressCanvas = ProgressCanvasFactory.getInstance()
        if isProgress:
            progressCanvas.start()
            self.commandAction(self.myCommandsFactory.SET_DISPLAYABLE, progressCanvas)
        self.destroyApp(unconditional)
        if isProgress:
            progressCanvas.end()
    

    @java_hints(unconditional="bool")
    def destroyApp(self, unconditional):
        from ab.org.allbinary.canvas.GameStatisticsFactory import GameStatisticsFactory
        from ab.org.allbinary.game.GameAdState import GameAdState
        from ab.org.allbinary.game.displayable.canvas.NullGameCanvasRunnable import NullGameCanvasRunnable
        from ab.org.allbinary.logic.communication.log.PreLogUtil import PreLogUtil
        METHOD_NAME = "GameMidlet::destroyApp"
        try:
            PreLogUtil.put(unicode(GameStatisticsFactory.getInstance()), self, METHOD_NAME)
            gameAdState = self.gameAdStateFactory.getCurrentInstance()
            gameAdState.getAdvertisements().stopAll()
            if not (java_predicate(self, "isDestroyed")):
                self.stopGameCanvasRunnableInterface()
                self.setGameCanvasRunnableInterface(NullGameCanvasRunnable.NULL_GAME_CANVAS_RUNNABLE)
                self.mediaShutdown()
            else:
                self.logUtil.putF("Midlet Managment Error: Midlet Should Only Be Destroyed Once", self, METHOD_NAME)
            java_super_call(super(GameMidlet, self), "destroyApp", True)
            PreLogUtil.put(self.commonStrings.END, self, METHOD_NAME)
        except (Exception, __import__('java.lang', fromlist=['Exception']).Exception) as e:
            self.logUtil.put(self.commonStrings.EXCEPTION, self, METHOD_NAME, e)
        self.logUtil.putF(self.commonStrings.END, self, METHOD_NAME)
    

    # throws MIDletStateChangeException
    def startApp(self):
        from ab.javax.microedition.midlet.MIDletStateChangeException import MIDletStateChangeException
        from ab.org.allbinary.game.GameAdState import GameAdState
        from ab.org.allbinary.game.displayable.canvas.NullGameCanvasRunnable import NullGameCanvasRunnable
        try:
            gameAdState = self.gameAdStateFactory.getCurrentInstance()
            gameAdState.getAdvertisements().startAll()
            START_APP = "startApp"
            self.logUtil.putF(self.commonStrings.START, self, START_APP)
            gameCanvasRunnableInterface = self.allbinaryGameCanvasRunnableInterface
            if gameCanvasRunnableInterface is NullGameCanvasRunnable.NULL_GAME_CANVAS_RUNNABLE:
                self.gameMidletStateFactory.setCurrentGameState(self.gameStateFactory.NO_GAME_STATE)
                self.setDemo()
            else:
                self.logUtil.putF("GameCanvasRunnableInterface is available", self, START_APP)
                if gameCanvasRunnableInterface is self.getCurrentDisplayable():
                    self.unPauseAppBackground(False)
                else:
                    self.logUtil.putF("GameCanvasRunnableInterface is not current displayable", self, START_APP)
        except (Exception, __import__('java.lang', fromlist=['Exception']).Exception) as e:
            self.logUtil.put(self.commonStrings.EXCEPTION, self, "startApp", e)
            self.destroyApp(False)
            self.notifyDestroyed()
    

    @java_hints(command="Command", displayable="Displayable")
    def commandAction(self, command, displayable):
        from ab.org.allbinary.game.midlet.GameMidletEventHandler import GameMidletEventHandler
        from ab.org.allbinary.game.midlet.GameMidletEventHandler import GameMidletEventHandler
        from ab.org.allbinary.game.midlet.DemoGameMidletEvent import DemoGameMidletEvent
        from ab.org.allbinary.game.midlet.DemoGameMidletStateFactory import DemoGameMidletStateFactory
        from ab.javax.microedition.lcdui.Command import Command
        from ab.javax.microedition.lcdui.Displayable import Displayable
        from ab.javax.microedition.lcdui.NullCanvas import NullCanvas
        from ab.org.allbinary.J2MEUtil import J2MEUtil
        from ab.org.allbinary.game.commands.GameCommandsFactory import GameCommandsFactory
        from ab.org.allbinary.game.configuration.GameOptionsForm import GameOptionsForm
        from ab.org.allbinary.game.configuration.InGameFeatures import InGameFeatures
        from ab.org.allbinary.game.configuration.InGameOptionsForm import InGameOptionsForm
        from ab.org.allbinary.game.configuration.InGameOptionsFormFactory import InGameOptionsFormFactory
        from ab.org.allbinary.game.configuration.LoadGameForm import LoadGameForm
        from ab.org.allbinary.game.configuration.feature.GameFeatureFormUtil import GameFeatureFormUtil
        from ab.org.allbinary.game.configuration.feature.MainFeatureFactory import MainFeatureFactory
        from ab.org.allbinary.game.configuration.persistance.GamePersistanceSingleton import GamePersistanceSingleton
        from ab.org.allbinary.game.configuration.persistance.KeyValuePersistance import KeyValuePersistance
        from ab.org.allbinary.game.displayable.canvas.AllBinaryGameCanvas import AllBinaryGameCanvas
        from ab.org.allbinary.game.displayable.canvas.GameCanvasRunnableInterface import GameCanvasRunnableInterface
        from ab.org.allbinary.game.displayable.canvas.GameInputMappingCanvas import GameInputMappingCanvas
        from ab.org.allbinary.game.displayable.canvas.GameInputMappingInstructionsCanvas import GameInputMappingInstructionsCanvas
        from ab.org.allbinary.game.displayable.canvas.MenuListener import MenuListener
        from ab.org.allbinary.game.displayable.canvas.NullGameCanvasRunnable import NullGameCanvasRunnable
        from ab.org.allbinary.game.input.TextNotificationUtil import TextNotificationUtil
        from ab.org.allbinary.game.layer.AllBinaryGameLayerManager import AllBinaryGameLayerManager
        from ab.org.allbinary.game.score.HighScoreCommands import HighScoreCommands
        from ab.org.allbinary.game.score.HighScoreCommandsFactory import HighScoreCommandsFactory
        from ab.org.allbinary.game.score.displayable.HighScoreTextBox import HighScoreTextBox
        from ab.org.allbinary.game.score.displayable.HighScoreUtil import HighScoreUtil
        from ab.org.allbinary.game.score.displayable.HighScoresCanvas import HighScoresCanvas
        from ab.org.allbinary.graphics.ResizableListenerHandler import ResizableListenerHandler
        from ab.org.allbinary.graphics.canvas.transition.progress.ProgressCanvas import ProgressCanvas
        from ab.org.allbinary.graphics.canvas.transition.progress.ProgressCanvasFactory import ProgressCanvasFactory
        from ab.org.allbinary.graphics.displayable.screen.CommandForm import CommandForm
        from ab.org.allbinary.input.event.VirtualKeyboardEventHandler import VirtualKeyboardEventHandler
        from ab.org.allbinary.input.motion.gesture.observer.BasicMotionGesturesHandler import BasicMotionGesturesHandler
        from ab.org.allbinary.logic.communication.log.PreLogUtil import PreLogUtil
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        from ab.org.allbinary.logic.system.security.licensing.InApplicationPurchaseFactory import InApplicationPurchaseFactory
        from ab.org.allbinary.logic.system.security.licensing.LockableFeature import LockableFeature
        from ab.org.allbinary.logic.system.security.licensing.LockableFeatureFactory import LockableFeatureFactory
        from ab.org.allbinary.media.audio.AllBinaryMediaManager import AllBinaryMediaManager
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        with java_monitor(self.lockObject):
            try:
                displayableAsString = self.NO_DISPLAYABLE
                if displayable is not None:
                    displayableAsString = unicode(displayable)
                label = self.NO_COMMAND
                if command is not None:
                    label = command.getLabel()
                PreLogUtil.put(unicode(StringMaker().append(self.COMMAND_NAME).append(label).append(self.DISPLAYABLE).append(displayableAsString)), self, self.COMMAND_ACTION)
                gameCommandsFactory = GameCommandsFactory.getInstance()
                allbinaryGameCanvasRunnableInterface = self.allbinaryGameCanvasRunnableInterface
                gameCanvasRunnableInterface = allbinaryGameCanvasRunnableInterface
                if command is gameCommandsFactory.SHOW_GAME_CANVAS:
                    if self.getDisplay().getCurrent() is not gameCanvasRunnableInterface and allbinaryGameCanvasRunnableInterface.getType() != NullGameCanvasRunnable.NULL_GAME_CANVAS_RUNNABLE.getType():
                        self.setDisplay(gameCanvasRunnableInterface)
                    self.unPauseAppBackground(False)
                elif command is gameCommandsFactory.CLOSE_AND_SHOW_GAME_CANVAS:
                    menuListener = displayable
                    menuListener.close()
                    self.setDisplay(gameCanvasRunnableInterface)
                    self.unPauseAppBackground(False)
                elif command is gameCommandsFactory.EXIT_COMMAND:
                    if GameMidletEventHandler.getInstance().getEventListenerInterfaceListP().size() == 0:
                        self.exitProgress(True)
                    GameMidletEventHandler.getInstance().fireEvent(DemoGameMidletEvent(self, DemoGameMidletStateFactory.getInstance().NONE))
                elif command is gameCommandsFactory.EXIT_WITHOUT_PROGRESS_COMMAND:
                    self.exitProgress(False)
                elif command is gameCommandsFactory.START_COMMAND or command is gameCommandsFactory.RESTART_COMMAND or command is gameCommandsFactory.CONTINUE_COMMAND:
                    if self.gameMidletStateFactory.getCurrentGameState() is not self.gameStateFactory.PLAYING_GAME_STATE or command is gameCommandsFactory.RESTART_COMMAND:
                        if java_predicate(self.gameStartTimeHelper, "isTimeTNT"):
                            if command is gameCommandsFactory.START_COMMAND and java_predicate(self, "isDemoLoading"):
                                self.logUtil.putF("Trying to Start Game Before Loading Complete", self, self.midletStrings.COMMAND_ACTION)
                            else:
                                self.startedBefore = True
                                self.createGame()
                                self.gameMidletStateFactory.setCurrentGameState(self.gameStateFactory.PLAYING_GAME_STATE)
                        else:
                            self.logUtil.putF("Starting Game Too Often", self, self.midletStrings.COMMAND_ACTION)
                    else:
                        self.logUtil.putF("Already in playing state", self, self.COMMAND_ACTION)
                elif command is gameCommandsFactory.BUY_COMMAND:
                    inApplicationPurchaseFactory = InApplicationPurchaseFactory.getInstance()
                    list_ = LockableFeatureFactory.getInstance().getList()
                    lockableFeature = list_.get(0)
                    if list_.size() > 0 and not (inApplicationPurchaseFactory.isPurchased(lockableFeature)):
                        inApplicationPurchaseFactory.purchase(lockableFeature)
                    else:
                        TextNotificationUtil.getInstance().fireSuccess("Already Purchased")
                elif command is gameCommandsFactory.QUIT_COMMAND:
                    if java_predicate(self.gameStartTimeHelper, "isTimeTNT"):
                        if isinstance(displayable, HighScoreTextBox):
                            menuListener = displayable
                            menuListener.close()
                        self.stopGameCanvasRunnableInterface()
                        self.gameMidletStateFactory.setCurrentGameState(self.gameStateFactory.NO_GAME_STATE)
                        self.setDemo()
                elif command is self.myCommandsFactory.RESUME_COMMAND:
                    self.unPauseAppBackground(False)
                elif command is self.myCommandsFactory.PAUSE_COMMAND:
                    self.pauseAppBackground(False)
                elif command is self.myCommandsFactory.SET_DISPLAYABLE:
                    self.pauseAppBackground(False)
                    self.setDisplay(displayable)
                elif command is gameCommandsFactory.SET_MENU_DISPLAYABLE:
                    self.pauseAppBackground(False)
                    menuListener = displayable
                    menuListener.open()
                    self.setDisplay(displayable)
                elif command is gameCommandsFactory.START_TRACE:
                    self.debugInterface.start()
                    gameCanvas = allbinaryGameCanvasRunnableInterface
                    gameCanvas.addCommand(gameCommandsFactory.STOP_TRACE)
                    gameCanvas.removeCommand(gameCommandsFactory.START_TRACE)
                elif command is gameCommandsFactory.STOP_TRACE:
                    self.pauseAppBackground(False)
                    self.debugInterface.stop()
                    self.unPauseAppBackground(False)
                    gameCanvas = allbinaryGameCanvasRunnableInterface
                    gameCanvas.addCommand(gameCommandsFactory.START_TRACE)
                    gameCanvas.removeCommand(gameCommandsFactory.STOP_TRACE)
                elif command is gameCommandsFactory.DEFAULT_OPTIONS:
                    tempDisplayable = displayable
                    if isinstance(tempDisplayable, GameOptionsForm):
                        GameFeatureFormUtil.getInstance().setDefault(tempDisplayable)
                elif command is GameInputMappingInstructionsCanvas.DISPLAY:
                    tempDisplayable = displayable
                    if isinstance(tempDisplayable, GameInputMappingCanvas):
                        gameInputMappingCanvas = tempDisplayable
                        gameInputMappingCanvas.update()
                    self.commandAction(gameCommandsFactory.SET_MENU_DISPLAYABLE, self.getInputMappingInstructionsCanvas())
                elif HighScoreCommandsFactory.getInstance().isHighScoreCommand(command):
                    tempDisplayable = displayable
                    if isinstance(tempDisplayable, HighScoresCanvas):
                        highScoresCanvas = tempDisplayable
                        highScoresCanvas.updateCommand(command)
                elif command is HighScoreCommands.getInstance().DISPLAY:
                    self.commandAction(gameCommandsFactory.SET_MENU_DISPLAYABLE, self.createHighScoresCanvas())
                elif command is GameInputMappingInstructionsCanvas.CLOSE:
                    menuListener = displayable
                    menuListener.close()
                    self.commandAction(GameInputMappingCanvas.DISPLAY, NullCanvas.NULL_CANVAS)
                elif command is GameInputMappingCanvas.DISPLAY:
                    if java_predicate(J2MEUtil, "isHTML"):
                        self.pauseAppBackground(False)
                    self.commandAction(gameCommandsFactory.SET_MENU_DISPLAYABLE, self.getInputMappingCanvas())
                elif command is GameInputMappingCanvas.DEFAULT:
                    tempDisplayable = displayable
                    if isinstance(tempDisplayable, GameInputMappingCanvas):
                        gameInputMappingCanvas = tempDisplayable
                        gameInputMappingCanvas.setDefault()
                elif command is InGameOptionsForm.DISPLAY:
                    self.pauseAppBackground(False)
                    progressCanvas = ProgressCanvasFactory.getInstance()
                    progressCanvas.addNormalPortion(50, "In Game Options")
                    layerManager = self.createGameLayerManager()
                    inGameOptionsFormFactory = InGameOptionsFormFactory.getInstance()
                    inGameOptionsFormFactory.init(self, InGameFeatures(), "Options In Game", layerManager.getBackgroundBasicColor(), layerManager.getForegroundBasicColor())
                    inGameOptionsForm = inGameOptionsFormFactory.get()
                    inGameOptionsForm.setItemStateListener(allbinaryGameCanvasRunnableInterface)
                    self.commandAction(gameCommandsFactory.SET_MENU_DISPLAYABLE, inGameOptionsForm)
                elif command is InGameOptionsForm.DEFAULT:
                    inGameOptionsForm = InGameOptionsFormFactory.getInstance().get()
                    GameFeatureFormUtil.getInstance().setDefault(inGameOptionsForm)
                elif command is gameCommandsFactory.DISPLAY_OPTIONS:
                    AllBinaryMediaManager.setMuted(True)
                    self.stopAll()
                    mainFeatureFactory = MainFeatureFactory.getInstance()
                    self.isFullScreen = self.features.isFeature(mainFeatureFactory.FULL_SCREEN)
                    ResizableListenerHandler.getInstance().fireEvent(True)
                    self.setResized(False)
                    self.commandAction(gameCommandsFactory.SET_MENU_DISPLAYABLE, self.getGameOptionsForm())
                elif command is gameCommandsFactory.CLOSE_OPTIONS:
                    ResizableListenerHandler.getInstance().fireEvent(False)
                    self.commandAction(gameCommandsFactory.CLOSE_AND_SHOW_GAME_CANVAS, displayable)
                    stringBuffer = StringMaker()
                    stringBuffer.append("Close isFullScreen/change: ")
                    stringBuffer.appendboolean(self.isFullScreen)
                    stringBuffer.appendboolean(self.fullScreenUtil.isScreenChange(self.isFullScreen))
                    stringBuffer.append(" isResized: ")
                    stringBuffer.appendboolean(java_predicate(self, "isResized"))
                    PreLogUtil.put(unicode(stringBuffer), self, self.COMMAND_ACTION)
                    if java_predicate(self, "isResized") or self.fullScreenUtil.isScreenChange(self.isFullScreen):
                        self.updateFullScreen()
                    AllBinaryMediaManager.setMuted(False)
                elif command is gameCommandsFactory.DISPLAY_LOAD_FORM:
                    self.pauseAppBackground(False)
                    keyValuePersistance = GamePersistanceSingleton.getInstance()
                    keyValuePersistance.clear()
                    keyValuePersistance.loadAll(self.abeClientInformation)
                    if self.getLoadGameForm() is CommandForm.getNullCommandForm():
                        layerManager = self.createGameLayerManager()
                        self.setLoadGameForm(LoadGameForm(self, "Load Game", layerManager.getBackgroundBasicColor(), layerManager.getForegroundBasicColor()))
                    else:
                        self.getLoadGameForm().update()
                    self.commandAction(gameCommandsFactory.SET_MENU_DISPLAYABLE, self.getLoadGameForm())
                elif command is gameCommandsFactory.LOAD_FILE:
                    loadGameForm = self.getLoadGameForm()
                    index = loadGameForm.getSelectedId()
                    if index != -1:
                        keyValuePersistance = GamePersistanceSingleton.getInstance()
                        self.setStartStateHashtable(keyValuePersistance.get(index))
                        menuListener = self.getLoadGameForm()
                        menuListener.close()
                        PreLogUtil.put(unicode(BasicMotionGesturesHandler.getInstance()), self, self.COMMAND_ACTION)
                        self.commandAction(gameCommandsFactory.START_COMMAND, NullCanvas.NULL_CANVAS)
                        PreLogUtil.put(unicode(BasicMotionGesturesHandler.getInstance()), self, self.COMMAND_ACTION)
                elif command is gameCommandsFactory.DELETE_FILE:
                    loadGameForm = self.getLoadGameForm()
                    index = loadGameForm.getSelectedText()
                    if index != -1:
                        keyValuePersistance = GamePersistanceSingleton.getInstance()
                        keyValuePersistance.delete(self.abeClientInformation, index)
                        keyValuePersistance.clear()
                        keyValuePersistance.loadAllSize(self.abeClientInformation, 1)
                        self.getLoadGameForm().update()
                elif command is gameCommandsFactory.SAVE:
                    keyValuePersistance = GamePersistanceSingleton.getInstance()
                    self.pauseAppBackground(False)
                    keyValuePersistance.save(self.abeClientInformation, self.getCurrentStateHashtable())
                    self.unPauseAppBackground(False)
                elif command is HighScoreUtil.SUBMIT_TEXTBOX_COMMAND:
                    self.logUtil.putF("Submitted Score", self, self.COMMAND_ACTION)
                    if isinstance(displayable, HighScoreTextBox):
                        highScoreTextBox = displayable
                        highScoreTextBox.submitted = True
                    allbinaryGameCanvasRunnableInterface.setHighScoreSubmitted(True)
                    self.commandAction(gameCommandsFactory.CLOSE_AND_SHOW_GAME_CANVAS, displayable)
                elif command is gameCommandsFactory.DISPLAY_ABOUT:
                    self.aboutCommandProcessor.process(self, gameCommandsFactory.SET_MENU_DISPLAYABLE, self.getAboutCanvas())
                elif command is gameCommandsFactory.OPEN_WEB_URL:
                    self.webCommandProcessor.process(self, gameCommandsFactory.OPEN_WEB_URL, NullCanvas.NULL_CANVAS)
                elif command is gameCommandsFactory.TOGGLE_KEYBOARD:
                    virtualKeyboardEventHandler = VirtualKeyboardEventHandler.getInstance()
                    virtualKeyboardEventHandler.fireEvent(virtualKeyboardEventHandler.SHOW_EVENT)
                elif ((command.getLabel() > gameCommandsFactory.TOGGLE_FULLSCREEN.getLabel()) - (command.getLabel() < gameCommandsFactory.TOGGLE_FULLSCREEN.getLabel())) == 0:
                    mainFeatureFactory = MainFeatureFactory.getInstance()
                    isFullScreen = self.features.isFeature(mainFeatureFactory.FULL_SCREEN)
                    if isFullScreen:
                        self.features.removeDefault(mainFeatureFactory.FULL_SCREEN)
                    else:
                        self.features.addDefault(mainFeatureFactory.FULL_SCREEN)
                    self.updateFullScreen()
            except (Exception, __import__('java.lang', fromlist=['Exception']).Exception) as e:
                self.logUtil.put(unicode(StringMaker().append(self.commonStrings.EXCEPTION_LABEL).append(command.getLabel())), self, self.midletStrings.COMMAND_ACTION, e)
                if command is not GameCommandsFactory.getInstance().EXIT_COMMAND:
                    self.exitProgress(False)
    

    def updateFullScreen(self):
        from ab.javax.microedition.lcdui.Canvas import Canvas
        from ab.javax.microedition.lcdui.Displayable import Displayable
        from ab.org.allbinary.game.configuration.feature.MainFeatureFactory import MainFeatureFactory
        mainFeatureFactory = MainFeatureFactory.getInstance()
        isFullScreen = self.features.isFeature(mainFeatureFactory.FULL_SCREEN)
        displayable = self.getDisplay().getCurrent()
        if isinstance(displayable, Canvas):
            canvas = displayable
            canvas.setFullScreenMode(isFullScreen)
    

    @java_hints(eventObject="AllBinaryEventObject")
    def onEvent(self, eventObject):
        from ab.org.allbinary.logic.communication.log.ForcedLogUtil import ForcedLogUtil
        from ab.org.allbinary.logic.util.event.AllBinaryEventObject import AllBinaryEventObject
        from ab.org.allbinary.logic.util.event.EventStrings import EventStrings
        ForcedLogUtil.log(EventStrings.getInstance().PERFORMANCE_MESSAGE, self)
    

    # throws Exception
    def getInputMappingInstructionsCanvas(self):
        from ab.org.allbinary.game.displayable.canvas.GameInputMappingInstructionsCanvas import GameInputMappingInstructionsCanvas
        from ab.org.allbinary.graphics.displayable.MyCanvas import MyCanvas
        return GameInputMappingInstructionsCanvas(self, self.createGameLayerManager())
    

    # throws Exception
    def getInputMappingCanvas(self):
        from ab.org.allbinary.game.displayable.canvas.GameInputMappingCanvas import GameInputMappingCanvas
        from ab.org.allbinary.graphics.displayable.MyCanvas import MyCanvas
        return GameInputMappingCanvas(self.abeClientInformation, self, self.createGameLayerManager(), self.getHelpPaintable())
    

    # throws Exception
    def getAboutCanvas(self):
        from ab.org.allbinary.game.displayable.canvas.BasicPaintablesCanvas import BasicPaintablesCanvas
        from ab.org.allbinary.graphics.displayable.CanvasStrings import CanvasStrings
        from ab.org.allbinary.graphics.displayable.MyCanvas import MyCanvas
        from ab.org.allbinary.graphics.displayable.screen.AboutPaintableFactory import AboutPaintableFactory
        return BasicPaintablesCanvas(self, CanvasStrings.getInstance().ABOUT, self.createGameLayerManager(), AboutPaintableFactory.getInstance().paintableArray)
    

    # throws Exception
    def getHelpPaintable(self):
        from ab.org.allbinary.game.paint.help.HelpPaintable import HelpPaintable
        raise Exception(self.commonStrings.NOT_IMPLEMENTED)
    

    # throws Exception
    def createHighScoresCanvas(self):
        from ab.org.allbinary.game.score.displayable.HighScoresCanvas import HighScoresCanvas
        raise Exception(self.commonStrings.NOT_IMPLEMENTED)
    

    # throws Exception
    def startGameCanvasRunnableInterface(self):
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        from ab.org.allbinary.thread.ThreadFactoryUtil import ThreadFactoryUtil
        threadFactoryUtil = ThreadFactoryUtil.getInstance()
        self.thread = threadFactoryUtil.getInstanceGameCanvasRunnable(self.allbinaryGameCanvasRunnableInterface)
        self.logUtil.putF(unicode(StringMaker().append("Thread Priority: ").appendint(int(self.thread.getPriority()))), self, "startGameCanvasRunnableInterface")
        self.allbinaryGameCanvasRunnableInterface.setThread(self.thread)
        threadFactoryUtil.start(self.thread)
    

    # throws Exception
    def stopGameCanvasRunnableInterface(self):
        from ab.org.allbinary.game.configuration.feature.MainFeatureFactory import MainFeatureFactory
        from ab.org.allbinary.game.displayable.canvas.GameCanvasRunnableInterface import GameCanvasRunnableInterface
        from ab.org.allbinary.game.displayable.canvas.GameEventHandlerUtil import GameEventHandlerUtil
        from ab.org.allbinary.game.displayable.canvas.NullGameCanvasRunnable import NullGameCanvasRunnable
        from ab.org.allbinary.game.layer.hud.event.GameNotificationEventHandler import GameNotificationEventHandler
        from ab.org.allbinary.graphics.canvas.transition.progress.ProgressCanvas import ProgressCanvas
        from ab.org.allbinary.graphics.canvas.transition.progress.ProgressCanvasFactory import ProgressCanvasFactory
        from ab.org.allbinary.graphics.color.ColorChangeEventHandler import ColorChangeEventHandler
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        from ab.org.allbinary.thread.ThreadUtil import ThreadUtil
        self.logUtil.putF(self.commonStrings.START, self, self.gameStrings.STOP_GAME_CANVAS_RUNNABLE_INTERFACE)
        GameNotificationEventHandler.getInstance().removeAllListeners()
        ColorChangeEventHandler.getInstance().removeAllListeners()
        GameEventHandlerUtil.removeAllListeners()
        gameCanvasRunnableInterface = self.allbinaryGameCanvasRunnableInterface
        if gameCanvasRunnableInterface is not NullGameCanvasRunnable.NULL_GAME_CANVAS_RUNNABLE:
            self.logUtil.putF(unicode(StringMaker().append("Set Running False: ").append(unicode(gameCanvasRunnableInterface))), self, self.gameStrings.STOP_GAME_CANVAS_RUNNABLE_INTERFACE)
            gameCanvasRunnableInterface.setRunning(False)
        else:
            self.logUtil.putF("StopGame - Could Not Stop", self, self.gameStrings.STOP_GAME_CANVAS_RUNNABLE_INTERFACE)
        ThreadUtil.getInstance().join(self.thread)
        progressCanvas = ProgressCanvasFactory.getInstance()
        if self.features.isFeature(MainFeatureFactory.getInstance().LOAD_ALL):
            progressCanvas.addNormalPortion(50, "Stopped Game Runnable")
        else:
            progressCanvas.addNormalPortion(50, "Stopped Main Runnable")
        self.logUtil.putF(self.commonStrings.END, self, self.gameStrings.STOP_GAME_CANVAS_RUNNABLE_INTERFACE)
    

    def getGameCanvasRunnableInterface(self):
        from ab.org.allbinary.game.displayable.canvas.GameCanvasRunnableInterface import GameCanvasRunnableInterface
        return self.allbinaryGameCanvasRunnableInterface
    

    @java_hints(gameCanvasRunnableInterface="GameCanvasRunnableInterface")
    def setGameCanvasRunnableInterface(self, gameCanvasRunnableInterface):
        from ab.org.allbinary.game.displayable.canvas.GameCanvasRunnableInterface import GameCanvasRunnableInterface
        self.allbinaryGameCanvasRunnableInterface = gameCanvasRunnableInterface
    

    def createGameLayerManager(self):
        from ab.org.allbinary.game.GameInfo import GameInfo
        from ab.org.allbinary.game.GameMode import GameMode
        from ab.org.allbinary.game.GameTypeFactory import GameTypeFactory
        from ab.org.allbinary.game.PlayerTypesFactory import PlayerTypesFactory
        from ab.org.allbinary.game.layer.AllBinaryGameLayerManager import AllBinaryGameLayerManager
        gameInfo = GameInfo(GameTypeFactory.getInstance().SINGLE_PLAYER, GameMode.SERVER, PlayerTypesFactory.getInstance().PLAYER_TYPE_ONE, 1, 1)
        return AllBinaryGameLayerManager(self.basicColorFactory.BLACK, self.basicColorFactory.WHITE, gameInfo)
    

    def getGameOptionsForm(self):
        from ab.org.allbinary.game.configuration.GameOptionsFormFactory import GameOptionsFormFactory
        from ab.org.allbinary.game.layer.AllBinaryGameLayerManager import AllBinaryGameLayerManager
        from ab.org.allbinary.graphics.displayable.screen.CommandForm import CommandForm
        layerManager = self.createGameLayerManager()
        return GameOptionsFormFactory.getInstance().init(self, "Game Options", layerManager.getBackgroundBasicColor(), layerManager.getForegroundBasicColor())
    

    # throws Exception
    def save(self):
        from ab.org.allbinary.game.configuration.persistance.GamePersistanceSingleton import GamePersistanceSingleton
        from ab.org.allbinary.util.ABHashtable import ABHashtable
        self.logUtil.putF(self.commonStrings.START, self, self.commonStrings.SAVE)
        hashtable = self.getCurrentStateHashtable()
        GamePersistanceSingleton.getInstance().save(self.abeClientInformation, hashtable)
    

    # throws Exception
    def getCurrentStateHashtable(self):
        from ab.java.util.Enumeration import Enumeration
        from ab.org.allbinary.game.displayable.canvas.NullGameCanvasRunnable import NullGameCanvasRunnable
        from ab.org.allbinary.logic.StdUtil import StdUtil
        from ab.org.allbinary.util.ABHashtable import ABHashtable
        self.logUtil.putF(self.commonStrings.START, self, "getCurrentStateHashtable")
        hashtable = StdUtil.getInstance().createHashtable()
        if self.allbinaryGameCanvasRunnableInterface is not NullGameCanvasRunnable.NULL_GAME_CANVAS_RUNNABLE:
            currentHashtable = self.allbinaryGameCanvasRunnableInterface.getCurrentStateHashtable()
            enumeration = currentHashtable.keys()
            key = None
            while self.enumerationUtil.hasMoreElements(enumeration):
                key = self.enumerationUtil.nextElement(enumeration)
                hashtable.put(key, currentHashtable.get(key))
        return hashtable
    

    @java_hints(loadGameForm="LoadGameForm")
    def setLoadGameForm(self, loadGameForm):
        from ab.org.allbinary.game.configuration.LoadGameForm import LoadGameForm
        self.loadGameForm = loadGameForm
    

    def getLoadGameForm(self):
        from ab.org.allbinary.graphics.displayable.screen.CommandForm import CommandForm
        return self.loadGameForm
    

    @java_hints(resized="bool")
    def setResized(self, resized):
        self.resized = resized
    

    def isResized(self):
        return self.resized
    

    def isDemoLoading(self):
        from ab.javax.microedition.lcdui.Displayable import Displayable
        from ab.org.allbinary.game.displayable.canvas.DemoCanvas import DemoCanvas
        if self.startedBefore:
            return False
        displayable = self.getDisplay().getCurrent()
        if isinstance(displayable, DemoCanvas):
            demoCanvas = displayable
            if java_predicate(demoCanvas, "isDemoLoading"):
                return True
        return False
# from java.util.Enumeration import Enumeration
# from javax.microedition.lcdui.Canvas import Canvas
# from javax.microedition.lcdui.Command import Command
# from javax.microedition.lcdui.Displayable import Displayable
# from javax.microedition.lcdui.NullCanvas import NullCanvas
# from javax.microedition.midlet.MIDletStateChangeException import MIDletStateChangeException
# from org.allbinary.J2MEUtil import J2MEUtil
# from org.allbinary.TsUtil import TsUtil
# from org.allbinary.business.advertisement.GameAdStateFactory import GameAdStateFactory
# from org.allbinary.canvas.FullScreenUtil import FullScreenUtil
# from org.allbinary.canvas.GameStatisticsFactory import GameStatisticsFactory
# from org.allbinary.debug.DebugFactory import DebugFactory
# from org.allbinary.debug.DebugInterface import DebugInterface
# from org.allbinary.game.GameAdState import GameAdState
# from org.allbinary.game.GameInfo import GameInfo
# from org.allbinary.game.GameMode import GameMode
# from org.allbinary.game.GameStrings import GameStrings
# from org.allbinary.game.GameTypeFactory import GameTypeFactory
# from org.allbinary.game.PlayerTypesFactory import PlayerTypesFactory
# from org.allbinary.game.commands.GameCommandsFactory import GameCommandsFactory
# from org.allbinary.game.configuration.GameOptionsForm import GameOptionsForm
# from org.allbinary.game.configuration.GameOptionsFormFactory import GameOptionsFormFactory
# from org.allbinary.game.configuration.InGameFeatures import InGameFeatures
# from org.allbinary.game.configuration.InGameOptionsForm import InGameOptionsForm
# from org.allbinary.game.configuration.InGameOptionsFormFactory import InGameOptionsFormFactory
# from org.allbinary.game.configuration.LoadGameForm import LoadGameForm
# from org.allbinary.game.configuration.event.ChangedGameFeatureListener import ChangedGameFeatureListener
# from org.allbinary.game.configuration.event.GameFeatureEventHandler import GameFeatureEventHandler
# from org.allbinary.game.configuration.feature.Features import Features
# from org.allbinary.game.configuration.feature.GameFeatureFormUtil import GameFeatureFormUtil
# from org.allbinary.game.configuration.feature.MainFeatureFactory import MainFeatureFactory
# from org.allbinary.game.configuration.persistance.GamePersistanceSingleton import GamePersistanceSingleton
# from org.allbinary.game.configuration.persistance.KeyValuePersistance import KeyValuePersistance
# from org.allbinary.game.displayable.canvas.AllBinaryGameCanvas import AllBinaryGameCanvas
# from org.allbinary.game.displayable.canvas.BasicPaintablesCanvas import BasicPaintablesCanvas
# from org.allbinary.game.displayable.canvas.DemoCanvas import DemoCanvas
# from org.allbinary.game.displayable.canvas.GameCanvasRunnableInterface import GameCanvasRunnableInterface
# from org.allbinary.game.displayable.canvas.GameEventHandlerUtil import GameEventHandlerUtil
# from org.allbinary.game.displayable.canvas.GameInputMappingCanvas import GameInputMappingCanvas
# from org.allbinary.game.displayable.canvas.GameInputMappingInstructionsCanvas import GameInputMappingInstructionsCanvas
# from org.allbinary.game.displayable.canvas.MenuListener import MenuListener
# from org.allbinary.game.displayable.canvas.NullGameCanvasRunnable import NullGameCanvasRunnable
# from org.allbinary.game.input.TextNotificationUtil import TextNotificationUtil
# from org.allbinary.game.layer.AllBinaryGameLayerManager import AllBinaryGameLayerManager
# from org.allbinary.game.layer.hud.event.GameNotificationEventHandler import GameNotificationEventHandler
# from org.allbinary.game.paint.help.HelpPaintable import HelpPaintable
# from org.allbinary.game.score.HighScoreCommands import HighScoreCommands
# from org.allbinary.game.score.HighScoreCommandsFactory import HighScoreCommandsFactory
# from org.allbinary.game.score.displayable.HighScoreTextBox import HighScoreTextBox
# from org.allbinary.game.score.displayable.HighScoreUtil import HighScoreUtil
# from org.allbinary.game.score.displayable.HighScoresCanvas import HighScoresCanvas
# from org.allbinary.game.state.GameStateFactory import GameStateFactory
# from org.allbinary.graphics.ResizableListenerHandler import ResizableListenerHandler
# from org.allbinary.graphics.canvas.transition.progress.ProgressCanvas import ProgressCanvas
# from org.allbinary.graphics.canvas.transition.progress.ProgressCanvasFactory import ProgressCanvasFactory
# from org.allbinary.graphics.color.BasicColorFactory import BasicColorFactory
# from org.allbinary.graphics.color.ColorChangeEventHandler import ColorChangeEventHandler
# from org.allbinary.graphics.displayable.CanvasStrings import CanvasStrings
# from org.allbinary.graphics.displayable.MyCanvas import MyCanvas
# from org.allbinary.graphics.displayable.command.MyCommandsFactory import MyCommandsFactory
# from org.allbinary.graphics.displayable.screen.AboutCommandProcessor import AboutCommandProcessor
# from org.allbinary.graphics.displayable.screen.AboutPaintableFactory import AboutPaintableFactory
# from org.allbinary.graphics.displayable.screen.CommandForm import CommandForm
# from org.allbinary.graphics.displayable.screen.WebCommandProcessor import WebCommandProcessor
# from org.allbinary.input.AllBinarySensorManager import AllBinarySensorManager
# from org.allbinary.input.event.VirtualKeyboardEventHandler import VirtualKeyboardEventHandler
# from org.allbinary.input.motion.gesture.observer.BasicMotionGesturesHandler import BasicMotionGesturesHandler
# from org.allbinary.logic.communication.log.ForcedLogUtil import ForcedLogUtil
# from org.allbinary.logic.communication.log.PreLogUtil import PreLogUtil
# from org.allbinary.logic.math.SmallIntegerSingletonFactory import SmallIntegerSingletonFactory
# from org.allbinary.logic.string.StringMaker import StringMaker
# from org.allbinary.logic.system.security.licensing.ClientInformationFactory import ClientInformationFactory
# from org.allbinary.logic.system.security.licensing.InApplicationPurchaseFactory import InApplicationPurchaseFactory
# from org.allbinary.logic.system.security.licensing.LockableFeature import LockableFeature
# from org.allbinary.logic.system.security.licensing.LockableFeatureFactory import LockableFeatureFactory
# from org.allbinary.logic.util.event.AllBinaryEventObject import AllBinaryEventObject
# from org.allbinary.logic.util.event.EventStrings import EventStrings
# from org.allbinary.media.audio.AllBinaryMediaManager import AllBinaryMediaManager
# from org.allbinary.midlet.MidletStrings import MidletStrings
# from org.allbinary.thread.NullThread import NullThread
# from org.allbinary.thread.ThreadFactoryUtil import ThreadFactoryUtil
# from org.allbinary.thread.ThreadUtil import ThreadUtil
# from org.allbinary.time.TimeDelayHelper import TimeDelayHelper
# from org.allbinary.util.BasicArrayList import BasicArrayList
# from org.allbinary.util.EnumerationUtil import EnumerationUtil
# from org.allbinary.logic.StdUtil import StdUtil
# from org.allbinary.thread.SynchObject import SynchObject
# from org.allbinary.util.ABHashtable import ABHashtable
from ab.org.allbinary.game.midlet.GameMidletStateFactory import GameMidletStateFactory


