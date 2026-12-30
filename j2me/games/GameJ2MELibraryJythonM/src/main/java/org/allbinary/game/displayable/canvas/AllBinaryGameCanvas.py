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

import time
from ab.java.lang.JavaMonitor import java_monitor, java_wait
from ab.java.lang.JavaRuntimeStatic import java_super_call
from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_predicate
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import java_substring, java_last_index_of, java_split, java_get_bytes, java_new_string, java_int_to_string
from ab.java.lang.JavaRuntimeStatic import java_index_of, java_trim, java_new_string, java_string_call, java_parse_int
import threading
from ab.java.lang.JavaRuntimeStatic import java_bases
from ab.org.allbinary.canvas.RunnableCanvas import RunnableCanvas
from ab.org.allbinary.game.IntermissionCompositeInterface import IntermissionCompositeInterface
from ab.org.allbinary.game.IntermissionEnableListenerInterface import IntermissionEnableListenerInterface
from ab.org.allbinary.graphics.displayable.event.DisplayChangeEventListener import DisplayChangeEventListener
from ab.org.allbinary.graphics.font.UpdateMyFontInterface import UpdateMyFontInterface
from ab.org.allbinary.game.displayable.canvas.AllBinaryGameCanvasInterface import AllBinaryGameCanvasInterface
from ab.org.allbinary.game.displayable.canvas.GameCanvasRunnableInterface import GameCanvasRunnableInterface
from ab.org.allbinary.game.displayable.canvas.MenuListener import MenuListener
from ab.org.allbinary.game.displayable.canvas.PopupMenuInterface import PopupMenuInterface


@java_inherited_overloads
class AllBinaryGameCanvas(object):
    __metaclass__ = __import__("ab.java.lang.JavaRuntimeStatic", fromlist=["java_class_with_bases"]).java_class_with_bases(java_bases(RunnableCanvas, AllBinaryGameCanvasInterface, GameCanvasRunnableInterface, MenuListener, IntermissionCompositeInterface, IntermissionEnableListenerInterface, PopupMenuInterface, DisplayChangeEventListener, UpdateMyFontInterface))
    id = 0
    TYPE = 2
    _lock = threading.RLock()
    def _java_defaults(self):
        vars(self).setdefault("basicColorFactory", None)
        vars(self).setdefault("basicSetColorUtil", None)
        vars(self).setdefault("touchFeatureFactory", None)
        vars(self).setdefault("openGLFeatureFactory", None)
        vars(self).setdefault("touchButtonFactory", None)
        vars(self).setdefault("gameAdStateFactory", None)
        vars(self).setdefault("gameStrings", None)
        vars(self).setdefault("gameInputStrings", None)
        vars(self).setdefault("gameStateFactory", None)
        vars(self).setdefault("gameTickTimeDelayHelper", None)
        vars(self).setdefault("gameTickDisplayInfoSingleton", None)
        vars(self).setdefault("gameRunnable", None)
        vars(self).setdefault("gamePauseRunnable", None)
        vars(self).setdefault("formUtil", None)
        vars(self).setdefault("myFormUtil", None)
        vars(self).setdefault("updateMyFontProcessor", None)
        vars(self).setdefault("myFontProcessor", None)
        vars(self).setdefault("gameSpecificPaintable", None)
        vars(self).setdefault("sensorGameUpdateProcessor", None)
        vars(self).setdefault("endGameInfo", None)
        vars(self).setdefault("startIntermissionInterface", None)
        vars(self).setdefault("endLevelIntermissionInterface", None)
        vars(self).setdefault("gameLayerManager", None)
        vars(self).setdefault("gameState", None)
        vars(self).setdefault("gameOver", False)
        vars(self).setdefault("initialized", False)
        vars(self).setdefault("gameStateTimeHelper", None)
        vars(self).setdefault("highScoresHelper", None)
        vars(self).setdefault("highScoreSubmitted", False)
        vars(self).setdefault("realHighScoresPaintable", None)
        vars(self).setdefault("highScoresPaintable", None)
        vars(self).setdefault("localPlayerGameInputList", None)
        vars(self).setdefault("isCheating", False)
        vars(self).setdefault("hashtable", None)
        vars(self).setdefault("isSingleKeyRepeatableProcessing", False)
        vars(self).setdefault("gameInitializationInterfaceFactoryInterface", None)
        vars(self).setdefault("touchButtonsPaintable", None)
        vars(self).setdefault("touchPaintable", None)
        vars(self).setdefault("cheatProcessor", None)
        vars(self).setdefault("gameInputProcessor", None)
        vars(self).setdefault("endGameProcessor", None)
        vars(self).setdefault("realEndGameProcessor", None)
        vars(self).setdefault("startIntermissionProcessor", None)
        vars(self).setdefault("realStartIntermissionProcessor", None)
        vars(self).setdefault("endGamePaintable", None)
        vars(self).setdefault("endGameStatePaintable", None)
        vars(self).setdefault("nonBotPaintable", None)
        vars(self).setdefault("intermissionPaintable", None)
        vars(self).setdefault("startIntermissionPaintable", None)
        vars(self).setdefault("mainStateProcessor", None)
        vars(self).setdefault("processGameProcessor", None)
        vars(self).setdefault("highScoresFactoryInterface", None)
        vars(self).setdefault("startLevel", 0)
        vars(self).setdefault("mainMenuInputProcessor", None)
        vars(self).setdefault("popupMenuInputProcessor", None)
        vars(self).setdefault("menuInputProcessor", None)
        vars(self).setdefault("menuForm", None)
        vars(self).setdefault("formPaintable", None)
        vars(self).setdefault("openMenuPaintable", None)
        vars(self).setdefault("menuPaintable", None)
        vars(self).setdefault("currentTouchInputFactory", None)
        vars(self).setdefault("colorFillPaintable", None)
        vars(self).setdefault("baseGameStatistics", None)
        vars(self).setdefault("primaryPlayerQueue", None)
        vars(self).setdefault("secondaryPlayerQueue", None)
        vars(self).setdefault("BUILD_GAME", None)
        vars(self).setdefault("gameTypeFactory", None)
        vars(self).setdefault("screenCapture", None)
        vars(self).setdefault("basicMotionGesturesHandler", None)
        vars(self).setdefault("gameKeyEventHandler", None)
        vars(self).setdefault("gameBehavior", None)
        vars(self).setdefault("menuBehavior", None)
        vars(self).setdefault("progressPaintable", None)
        vars(self).setdefault("fontHeightP", 0)
        vars(self).setdefault("gameCanvasStartListener", None)
        vars(self).setdefault("rawGameInputProcessor", None)
        vars(self).setdefault("rawInputProcessor", None)
        vars(self).setdefault("inputProcessor", None)
        vars(self).setdefault("YIELD_SLEEP", 0)

    def _init_fields(self):
        from ab.org.allbinary.business.advertisement.GameAdStateFactory import GameAdStateFactory
        from ab.org.allbinary.canvas.GameStatisticsFactory import GameStatisticsFactory
        from ab.org.allbinary.canvas.Processor import Processor
        from ab.org.allbinary.game.GameStrings import GameStrings
        from ab.org.allbinary.game.GameTypeFactory import GameTypeFactory
        from ab.org.allbinary.game.Intermission import Intermission
        from ab.org.allbinary.game.configuration.feature.TouchFeatureFactory import TouchFeatureFactory
        from ab.org.allbinary.game.init.BasicBuildGameInitializerFactory import BasicBuildGameInitializerFactory
        from ab.org.allbinary.game.input.GameInputStrings import GameInputStrings
        from ab.org.allbinary.game.input.NoPlayerGameInput import NoPlayerGameInput
        from ab.org.allbinary.game.input.event.GameKeyEventHandler import GameKeyEventHandler
        from ab.org.allbinary.game.layer.AllBinaryGameLayerManager import AllBinaryGameLayerManager
        from ab.org.allbinary.game.paint.ColorFillPaintableFactory import ColorFillPaintableFactory
        from ab.org.allbinary.game.score.HighScoresPaintable import HighScoresPaintable
        from ab.org.allbinary.game.state.GameStateFactory import GameStateFactory
        from ab.org.allbinary.graphics.ScreenCaptureFactory import ScreenCaptureFactory
        from ab.org.allbinary.graphics.canvas.transition.progress.ProgressCanvasFactory import ProgressCanvasFactory
        from ab.org.allbinary.graphics.color.BasicColorFactory import BasicColorFactory
        from ab.org.allbinary.graphics.color.BasicColorSetUtil import BasicColorSetUtil
        from ab.org.allbinary.graphics.displayable.GameTickDisplayInfoSingleton import GameTickDisplayInfoSingleton
        from ab.org.allbinary.graphics.font.UpdateMyFontProcessor import UpdateMyFontProcessor
        from ab.org.allbinary.graphics.form.ScrollSelectionForm import ScrollSelectionForm
        from ab.org.allbinary.graphics.opengles.OpenGLFeatureFactory import OpenGLFeatureFactory
        from ab.org.allbinary.graphics.paint.NullInitUpdatePaintable import NullInitUpdatePaintable
        from ab.org.allbinary.graphics.paint.NullPaintable import NullPaintable
        from ab.org.allbinary.input.gyro.SingleSensorGameUpdateProcessor import SingleSensorGameUpdateProcessor
        from ab.org.allbinary.input.motion.button.NoButtonsTouchInputFactory import NoButtonsTouchInputFactory
        from ab.org.allbinary.input.motion.button.TouchButtonFactory import TouchButtonFactory
        from ab.org.allbinary.input.motion.gesture.observer.BasicMotionGesturesHandler import BasicMotionGesturesHandler
        from ab.org.allbinary.media.audio.PrimaryPlayerQueueFactory import PrimaryPlayerQueueFactory
        from ab.org.allbinary.media.audio.SecondaryPlayerQueueFactory import SecondaryPlayerQueueFactory
        from ab.org.allbinary.time.GameTickTimeDelayHelperFactory import GameTickTimeDelayHelperFactory
        from ab.org.allbinary.time.TimeDelayHelper import TimeDelayHelper
        from ab.org.allbinary.util.BasicArrayListD import BasicArrayListD
        self.basicColorFactory = BasicColorFactory.getInstance()
        self.basicSetColorUtil = BasicColorSetUtil.getInstance()
        self.touchFeatureFactory = TouchFeatureFactory.getInstance()
        self.openGLFeatureFactory = OpenGLFeatureFactory.getInstance()
        self.touchButtonFactory = TouchButtonFactory.getInstance()
        self.gameAdStateFactory = GameAdStateFactory.getInstance()
        self.gameStrings = GameStrings.getInstance()
        self.gameInputStrings = GameInputStrings.getInstance()
        self.gameStateFactory = GameStateFactory.getInstance()
        self.gameTickTimeDelayHelper = GameTickTimeDelayHelperFactory.getInstance()
        self.gameTickDisplayInfoSingleton = GameTickDisplayInfoSingleton.getInstance()
        self.gameRunnable = GameCanvasRunnable(self)
        self.gamePauseRunnable = GameCanvasPauseRunnable(self)
        self.formUtil = FormUtil.getInstance()
        self.myFormUtil = MyFormUtil.getInstance()
        self.updateMyFontProcessor = UpdateMyFontProcessor(self)
        self.myFontProcessor = self.updateMyFontProcessor
        self.gameSpecificPaintable = NullPaintable.getInstance()
        self.sensorGameUpdateProcessor = SingleSensorGameUpdateProcessor()
        self.endGameInfo = EndGameInfo()
        self.startIntermissionInterface = Intermission()
        self.endLevelIntermissionInterface = Intermission()
        self.gameLayerManager = AllBinaryGameLayerManager.getNullInstance()
        self.gameState = self.gameStateFactory.NO_GAME_STATE
        if "gameOver" not in vars(self): self.gameOver = False
        if "initialized" not in vars(self): self.initialized = False
        self.gameStateTimeHelper = TimeDelayHelper(0)
        if "highScoresHelper" not in vars(self): self.highScoresHelper = None
        if "highScoreSubmitted" not in vars(self): self.highScoreSubmitted = False
        self.realHighScoresPaintable = HighScoresPaintable()
        self.highScoresPaintable = NullPaintable.getInstance()
        self.localPlayerGameInputList = BasicArrayListD()
        if "isCheating" not in vars(self): self.isCheating = False
        self.hashtable = self.stdUtil.NULL_TABLE
        if "isSingleKeyRepeatableProcessing" not in vars(self): self.isSingleKeyRepeatableProcessing = False
        self.gameInitializationInterfaceFactoryInterface = BasicBuildGameInitializerFactory.NULL_BASE_BUILD_GMAE_INITIALIZER_FACTORY
        self.touchButtonsPaintable = NullPaintable.getInstance()
        self.touchPaintable = NullPaintable.getInstance()
        self.cheatProcessor = NoPlayerGameInput.getInstance()
        self.gameInputProcessor = Processor.getInstance()
        self.endGameProcessor = Processor.getInstance()
        self.realEndGameProcessor = Processor.getInstance()
        self.startIntermissionProcessor = Processor.getInstance()
        self.realStartIntermissionProcessor = Processor.getInstance()
        self.endGamePaintable = NullPaintable.getInstance()
        self.endGameStatePaintable = NullPaintable.getInstance()
        self.nonBotPaintable = NullPaintable.getInstance()
        self.intermissionPaintable = NullPaintable.getInstance()
        self.startIntermissionPaintable = NullInitUpdatePaintable.getInstance()
        self.mainStateProcessor = Processor.getInstance()
        self.processGameProcessor = Processor.getInstance()
        if "highScoresFactoryInterface" not in vars(self): self.highScoresFactoryInterface = None
        if "startLevel" not in vars(self): self.startLevel = 0
        self.mainMenuInputProcessor = NoMenuInputProcessor.getInstance()
        self.popupMenuInputProcessor = NoMenuInputProcessor.getInstance()
        self.menuInputProcessor = NoMenuInputProcessor.getInstance()
        self.menuForm = ScrollSelectionForm.getNullScrollSelectionForm()
        self.formPaintable = NullPaintable.getInstance()
        self.openMenuPaintable = NullPaintable.getInstance()
        self.menuPaintable = NullPaintable.getInstance()
        self.currentTouchInputFactory = NoButtonsTouchInputFactory.getInstance()
        self.colorFillPaintable = ColorFillPaintableFactory.getInstance().getInstance(self.basicColorFactory.BLACK, True)
        self.baseGameStatistics = GameStatisticsFactory.getInstance()
        self.primaryPlayerQueue = PrimaryPlayerQueueFactory.getInstance()
        self.secondaryPlayerQueue = SecondaryPlayerQueueFactory.getInstance()
        self.BUILD_GAME = "buildGame"
        self.gameTypeFactory = GameTypeFactory.getInstance()
        self.screenCapture = ScreenCaptureFactory.getInstance()
        self.basicMotionGesturesHandler = BasicMotionGesturesHandler.getInstance()
        self.gameKeyEventHandler = GameKeyEventHandler.getInstance()
        if "gameBehavior" not in vars(self): self.gameBehavior = None
        if "menuBehavior" not in vars(self): self.menuBehavior = None
        self.progressPaintable = ProgressCanvasFactory.getLazyInstance()
        if "fontHeightP" not in vars(self): self.fontHeightP = 0
        self.gameCanvasStartListener = NullDemoPaintable.NULL_DEMO_PAINTABLE
        self.rawGameInputProcessor = GameCanvasInputProcessor(self)
        self.rawInputProcessor = FormInputProcessor(self)
        self.inputProcessor = self.getRawGameInputProcessor()
        self.YIELD_SLEEP = 100
    

    @java_hints(commandListener="CommandListener", gameLayerManager="AllBinaryGameLayerManager", highScoresFactoryInterface="HighScoresFactoryInterface", gameInitializationInterfaceFactoryInterface="BasicBuildGameInitializerFactory", buffered="bool")
    def __init__(self, commandListener, gameLayerManager, highScoresFactoryInterface, gameInitializationInterfaceFactoryInterface, buffered):
        AllBinaryGameCanvas._java_defaults(self)
        from ab.org.allbinary.game.displayable.canvas.BaseGameBehavior import BaseGameBehavior
        from ab.org.allbinary.game.displayable.canvas.DemoGameBehavior import DemoGameBehavior
        from ab.org.allbinary.game.displayable.canvas.BaseMenuBehavior import BaseMenuBehavior
        from ab.javax.microedition.lcdui.CommandListener import CommandListener
        from ab.org.allbinary.game.init.BasicBuildGameInitializerFactory import BasicBuildGameInitializerFactory
        from ab.org.allbinary.game.layer.AllBinaryGameLayerManager import AllBinaryGameLayerManager
        from ab.org.allbinary.game.score.HighScoresFactoryInterface import HighScoresFactoryInterface
        from ab.org.allbinary.graphics.displayable.CanvasStrings import CanvasStrings
        from ab.org.allbinary.graphics.displayable.event.DisplayChangeEventHandler import DisplayChangeEventHandler
        super(AllBinaryGameCanvas, self).__init__(commandListener, CanvasStrings.getInstance().EMPTY_CHILD_NAME_LIST, True)
        AllBinaryGameCanvas._init_fields(self)
        self.highScoresHelper = highScoresFactoryInterface.createHighScoresHelper()
        self.gameInitializationInterfaceFactoryInterface = gameInitializationInterfaceFactoryInterface
        self.init(gameLayerManager, buffered)
        self.highScoresFactoryInterface = highScoresFactoryInterface
        if self.gameLayerManager.getGameInfo().getGameType() is self.gameTypeFactory.BOT or self.gameLayerManager.getGameInfo().getGameType() is self.gameTypeFactory.NONE:
            self.gameBehavior = DemoGameBehavior.getInstance()
            self.menuBehavior = BaseMenuBehavior.getInstance()
        else:
            self.gameBehavior = BaseGameBehavior.getInstance()
            self.menuBehavior = self.getInGameMenuBehavior()
        self.initPopupMenu()
        self.initMenu()
        self.initSpecialPaint()
        DisplayChangeEventHandler.getInstance().addListenerInterface(self)
    

    @java_hints(graphics="Graphics")
    def updateMeasurement(self, graphics):
        from ab.org.allbinary.game.displayable.canvas.NoMenuInputProcessor import NoMenuInputProcessor
        from ab.javax.microedition.lcdui.Font import Font
        from ab.javax.microedition.lcdui.Graphics import Graphics
        from ab.org.allbinary.graphics.Rectangle import Rectangle
        from ab.org.allbinary.graphics.font.MyFontProcessor import MyFontProcessor
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        try:
            font = graphics.getFont()
            self.logUtil.putF(unicode(StringMaker().append(self.commonStrings.START).append(self.canvasStrings.FD_WIDTH).appendint(int(MyFontProcessor.defaultCharWidth(font))).append(self.canvasStrings.FD_HEIGHT).appendint(int(font.getHeight()))), self, self.canvasStrings.UPDATE_MEASUREMENT)
            self.fontHeightP = font.getHeight()
            self.myFormUtil.updateMeasurement(graphics)
            popupMenuRectangle = self.myFormUtil.getPopupMenuRectangle()
            basicPopupMenuPaintable = (self.getOpenMenuPaintable())
            basicPopupMenuPaintable.init(popupMenuRectangle)
            if self.getPopupMenuInputProcessor() is not NoMenuInputProcessor.getInstance():
                popupMenuInputProcessor = (self.getPopupMenuInputProcessor())
                popupMenuInputProcessor.init(popupMenuRectangle)
            self.myFontProcessor = MyFontProcessor.getInstance()
        except (Exception, __import__('java.lang', fromlist=['Exception']).Exception) as e:
            self.logUtil.put(self.commonStrings.EXCEPTION, self, self.canvasStrings.ON_DISPLAY_CHANGE_EVENT, e)
    

    def getInGameMenuBehavior(self):
        from ab.org.allbinary.game.displayable.canvas.InGameMenuBehavior import InGameMenuBehavior
        return InGameMenuBehavior.getInstance()
    

    def setCurrentThread(self):
        from ab.org.allbinary.J2MEUtil import J2MEUtil
        if java_predicate(J2MEUtil, "isHTML"):
            java_super_call(super(AllBinaryGameCanvas, self), "setCurrentThreadFake")
        else:
            java_super_call(super(AllBinaryGameCanvas, self), "setCurrentThread")
    

    @java_hints(eventObject="AllBinaryEventObject")
    def onEvent(self, eventObject):
        from ab.org.allbinary.logic.communication.log.ForcedLogUtil import ForcedLogUtil
        from ab.org.allbinary.logic.util.event.AllBinaryEventObject import AllBinaryEventObject
        from ab.org.allbinary.logic.util.event.EventStrings import EventStrings
        ForcedLogUtil.log(EventStrings.getInstance().PERFORMANCE_MESSAGE, self)
    

    @java_hints(displayChangeEvent="DisplayChangeEvent")
    def onDisplayChangeEvent(self, displayChangeEvent):
        from ab.org.allbinary.graphics.displayable.DisplayInfoSingleton import DisplayInfoSingleton
        from ab.org.allbinary.graphics.displayable.event.DisplayChangeEvent import DisplayChangeEvent
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        try:
            self.logUtil.putF(unicode(StringMaker().append(self.commonStrings.START).append(unicode(DisplayInfoSingleton.getInstance()))), self, self.canvasStrings.UPDATE_MEASUREMENT)
            self.myFontProcessor = self.updateMyFontProcessor
            self.menuBehavior.onDisplayChangeEvent(self, displayChangeEvent)
        except (Exception, __import__('java.lang', fromlist=['Exception']).Exception) as e:
            self.logUtil.put(self.commonStrings.EXCEPTION, self, self.canvasStrings.ON_DISPLAY_CHANGE_EVENT, e)
    

    # throws Exception
    @java_hints(displayChangeEvent="DisplayChangeEvent")
    def updateMenuFromEvent(self, displayChangeEvent):
        from ab.org.allbinary.graphics.Rectangle import Rectangle
        from ab.org.allbinary.graphics.displayable.event.DisplayChangeEvent import DisplayChangeEvent
        from ab.org.allbinary.graphics.form.FormType import FormType
        from ab.org.allbinary.graphics.form.FormTypeFactory import FormTypeFactory
        from ab.org.allbinary.input.motion.button.NoButtonsTouchInputFactory import NoButtonsTouchInputFactory
        formType = FormTypeFactory.getInstance().getFormType()
        rectangle = self.formUtil.createFormRectangle()
        self.menuForm.init(rectangle, formType)
        if self.currentTouchInputFactory is not NoButtonsTouchInputFactory.getInstance():
            self.touchButtonFactory.toggle(java_predicate(self, "isPaused"), self.currentTouchInputFactory.getList())
        self.myFontProcessor = self.updateMyFontProcessor
    

    # throws Exception
    def processSleep(self):
        from ab.org.allbinary.media.audio.AllBinaryMediaManager import AllBinaryMediaManager
        java_super_call(super(AllBinaryGameCanvas, self), "processSleep")
        if AllBinaryMediaManager.update():
            if not (self.primaryPlayerQueue.process()):
                self.secondaryPlayerQueue.process()
        if self.menuInputProcessor.processInputList() != -1:
            self.runnableCanvasRefreshHelper.process()
    

    # throws Exception
    def initPopupMenu(self):
        from ab.org.allbinary.game.displayable.canvas.NoMenuInputProcessor import NoMenuInputProcessor
        from ab.org.allbinary.game.displayable.canvas.BasicPopupMenuPaintable import BasicPopupMenuPaintable
        from ab.org.allbinary.game.displayable.canvas.PopupMenuInputProcessor import PopupMenuInputProcessor
        from ab.org.allbinary.game.configuration.feature.Features import Features
        from ab.org.allbinary.graphics.Rectangle import Rectangle
        from ab.org.allbinary.util.BasicArrayListD import BasicArrayListD
        if self.popupMenuInputProcessor is NoMenuInputProcessor.getInstance():
            features = Features.getInstance()
            popupMenuRectangle = self.myFormUtil.getPopupMenuRectangle()
            if features.isFeature(self.touchFeatureFactory.TOUCH_ENABLED):
                self.setOpenMenuPaintable(BasicPopupMenuPaintable(popupMenuRectangle, self.gameLayerManager.getBackgroundBasicColor(), self.gameLayerManager.getForegroundBasicColor()))
                self.setPopupMenuInputProcessor(PopupMenuInputProcessor(BasicArrayListD(), -1, self, popupMenuRectangle))
        else:
            pass
    

    def initMenu(self):
        try:
            self.menuBehavior.initMenu(self)
        except (Exception, __import__('java.lang', fromlist=['Exception']).Exception) as e:
            self.logUtil.put(self.commonStrings.EXCEPTION, self, "initMenu", e)
    

    # throws Exception
    def initMenu2(self):
        from ab.org.allbinary.game.displayable.canvas.GameLimitedCommandTextItemArrayFactory import GameLimitedCommandTextItemArrayFactory
        from ab.org.allbinary.game.displayable.canvas.PopupCommandFormInputProcessor import PopupCommandFormInputProcessor
        from ab.org.allbinary.game.configuration.feature.Features import Features
        from ab.org.allbinary.graphics.Rectangle import Rectangle
        from ab.org.allbinary.graphics.form.CommandCurrentSelectionFormFactory import CommandCurrentSelectionFormFactory
        from ab.org.allbinary.graphics.form.FormPaintable import FormPaintable
        from ab.org.allbinary.graphics.form.FormType import FormType
        from ab.org.allbinary.graphics.form.FormTypeFactory import FormTypeFactory
        from ab.org.allbinary.graphics.form.ScrollSelectionForm import ScrollSelectionForm
        from ab.org.allbinary.graphics.form.ScrollSelectionFormNoneFactory import ScrollSelectionFormNoneFactory
        from ab.org.allbinary.graphics.form.item.CommandTextItemArrayFactory import CommandTextItemArrayFactory
        from ab.org.allbinary.graphics.form.item.ABCustomItem import ABCustomItem
        from ab.org.allbinary.logic.string.StringUtil import StringUtil
        from ab.org.allbinary.util.BasicArrayListD import BasicArrayListD
        self.closeMenu()
        formType = FormTypeFactory.getInstance().getFormType()
        gameLimitedCommandTextItemArrayFactory = GameLimitedCommandTextItemArrayFactory.getInstance()
        commandTextItemArrayFactory = gameLimitedCommandTextItemArrayFactory.getCommandTextItemArrayFactory()
        items = commandTextItemArrayFactory.getInstance(self.getCommandStack(), self.gameLayerManager.getBackgroundBasicColor(), self.gameLayerManager.getForegroundBasicColor())
        rectangle = self.formUtil.createFormRectangle()
        self.setMenuForm(CommandCurrentSelectionFormFactory.getInstance(StringUtil.getInstance().EMPTY_STRING, items, rectangle, formType, 25, False, self.gameLayerManager.getBackgroundBasicColor(), self.gameLayerManager.getForegroundBasicColor()))
        scrollSelectionForm = self.getMenuForm()
        features = Features.getInstance()
        if features.isFeature(self.touchFeatureFactory.TOUCH_ENABLED):
            self.mainMenuInputProcessor = PopupCommandFormInputProcessor(BasicArrayListD(), -1, self, scrollSelectionForm, self.getPopupMenuInputProcessor())
        else:
            pass
        self.setMenuInputProcessor(self.getPopupMenuInputProcessor())
        if scrollSelectionForm is not ScrollSelectionFormNoneFactory.getInstance():
            self.setFormPaintable(FormPaintable(scrollSelectionForm))
        else:
            pass
        self.closeMenu()
    

    def updateMenu(self):
        try:
            self.menuBehavior.updateMenu(self)
        except (Exception, __import__('java.lang', fromlist=['Exception']).Exception) as e:
            self.logUtil.put(self.commonStrings.EXCEPTION, self, "initMenu", e)
    

    # throws Exception
    def updateMenu2(self):
        from ab.org.allbinary.game.displayable.canvas.GameLimitedCommandTextItemArrayFactory import GameLimitedCommandTextItemArrayFactory
        from ab.org.allbinary.graphics.Rectangle import Rectangle
        from ab.org.allbinary.graphics.form.FormType import FormType
        from ab.org.allbinary.graphics.form.FormTypeFactory import FormTypeFactory
        from ab.org.allbinary.graphics.form.ScrollSelectionForm import ScrollSelectionForm
        from ab.org.allbinary.graphics.form.item.CommandTextItemArrayFactory import CommandTextItemArrayFactory
        from ab.org.allbinary.graphics.form.item.ABCustomItem import ABCustomItem
        scrollSelectionForm = self.getMenuForm()
        scrollSelectionForm.deleteAll()
        gameLimitedCommandTextItemArrayFactory = GameLimitedCommandTextItemArrayFactory.getInstance()
        commandTextItemArrayFactory = gameLimitedCommandTextItemArrayFactory.getCommandTextItemArrayFactory()
        items = commandTextItemArrayFactory.getInstance(self.getCommandStack(), self.gameLayerManager.getBackgroundBasicColor(), self.gameLayerManager.getForegroundBasicColor())
        size = len(items)
        for index in range(0, size):
            scrollSelectionForm.append(items[index])
        formType = FormTypeFactory.getInstance().getFormType()
        rectangle = self.formUtil.createFormRectangle()
        scrollSelectionForm.init(rectangle, formType)
    

    def pause(self):
        from ab.org.allbinary.util.BasicArrayListUtil import BasicArrayListUtil
        with java_monitor(self.lockObject):
            self.gameBehavior.pause(self)
            self.closeMenu()
            java_super_call(super(AllBinaryGameCanvas, self), "pause")
            self.touchButtonFactory.toggle(java_predicate(self, "isPaused"), BasicArrayListUtil.getInstance().getImmutableInstance())
            self.tsUtil.gc()
    

    def unPause(self):
        from ab.org.allbinary.util.BasicArrayListUtil import BasicArrayListUtil
        with java_monitor(self.lockObject):
            self.logUtil.putF(self.commonStrings.START, self, self.gameStrings.UNPAUSE)
            self.closeMenu()
            self.tsUtil.gc()
            java_super_call(super(AllBinaryGameCanvas, self), "unPause")
            self.touchButtonFactory.toggle(java_predicate(self, "isPaused"), BasicArrayListUtil.getInstance().getImmutableInstance())
            self.gameBehavior.unPause(self)
    

    def isPausable(self):
        from ab.org.allbinary.game.displayable.canvas.NullWaitGameRunnable import NullWaitGameRunnable
        from ab.org.allbinary.graphics.opengles.CurrentDisplayableFactory import CurrentDisplayableFactory
        if CurrentDisplayableFactory.getInstance().getUsedRunnable() is NullWaitGameRunnable.getInstance():
            return True
        else:
            return False
    

    # throws Exception
    def popupMenu(self):
        self.menuBehavior.popupMenu(self)
    

    # throws Exception
    def popupMenu2(self):
        from ab.org.allbinary.media.audio.SelectSound import SelectSound
        self.primaryPlayerQueue.add(SelectSound.getInstance())
        self.setMenuPaintable(self.getFormPaintable())
        self.setMenuInputProcessor(self.mainMenuInputProcessor)
        self.basicMotionGesturesHandler.addListenerInterface(self.mainMenuInputProcessor)
        self.gameKeyEventHandler.addListener(self.mainMenuInputProcessor)
    

    # throws Exception
    def toggleMenu(self):
        from ab.org.allbinary.media.audio.SelectSound import SelectSound
        self.logUtil.putF(self.commonStrings.START, self, self.gameStrings.TOGGLE_MENU)
        if self.getMenuPaintable() is self.getOpenMenuPaintable():
            self.pause()
            self.updateMenu()
            self.popupMenu()
        elif self.getMenuPaintable() is self.getFormPaintable():
            self.primaryPlayerQueue.add(SelectSound.getInstance())
            self.unPause()
    

    def closeMenu(self):
        self.menuBehavior.closeMenu(self)
    

    def closeMenu2(self):
        self.setMenuPaintable(self.getOpenMenuPaintable())
        self.basicMotionGesturesHandler.removeListener(self.mainMenuInputProcessor)
        self.gameKeyEventHandler.removeListener(self.mainMenuInputProcessor)
        self.setMenuInputProcessor(self.getPopupMenuInputProcessor())
    

    def open(self):
        self.basicMotionGesturesHandler.addListenerInterface(self.menuInputProcessor)
        self.gameKeyEventHandler.addListener(self.menuInputProcessor)
    

    def close(self):
        self.basicMotionGesturesHandler.removeListener(self.menuInputProcessor)
        self.gameKeyEventHandler.removeListener(self.menuInputProcessor)
        popupMenuInputProcessor = self.getPopupMenuInputProcessor()
        if popupMenuInputProcessor is not self.menuInputProcessor:
            self.basicMotionGesturesHandler.removeListener(popupMenuInputProcessor)
            self.gameKeyEventHandler.removeListener(popupMenuInputProcessor)
        self.primaryPlayerQueue.clear()
        self.secondaryPlayerQueue.clear()
    

    # throws Exception
    def processorInit(self):
        from ab.org.allbinary.canvas.Processor import Processor
        self.setMainStateProcessor(Processor.getInstance())
        self.setProcessGameProcessorInit()
    

    def setProcessGameProcessorInit(self):
        from ab.org.allbinary.game.displayable.canvas.GameProcessor import GameProcessor
        self.setProcessGameProcessor(GameProcessor(self))
    

    def initSpecialPaint(self):
        self.menuBehavior.initSpecialPaint(self)
    

    # throws Exception
    @java_hints(gameLayerManager="AllBinaryGameLayerManager", buffered="bool")
    def init(self, gameLayerManager, buffered):
        from ab.org.allbinary.game.displayable.canvas.CheatGameInputProcessor import CheatGameInputProcessor
        from ab.org.allbinary.game.displayable.canvas.EndGameProcessor import EndGameProcessor
        from ab.org.allbinary.game.displayable.canvas.StartIntermissionProcessor import StartIntermissionProcessor
        from ab.org.allbinary.game.displayable.canvas.EndGamePaintable import EndGamePaintable
        from ab.org.allbinary.canvas.Processor import Processor
        from ab.org.allbinary.game.configuration.feature.Features import Features
        from ab.org.allbinary.game.configuration.feature.GameFeatureFactory import GameFeatureFactory
        from ab.org.allbinary.game.input.NoPlayerGameInput import NoPlayerGameInput
        from ab.org.allbinary.game.layer.AllBinaryGameLayerManager import AllBinaryGameLayerManager
        from ab.org.allbinary.graphics.paint.NullPaintable import NullPaintable
        self.gameStateTimeHelper.setStartTimeTNT()
        self.setHighScoreSubmitted(False)
        self.setLayerManager(gameLayerManager)
        if not (buffered):
            BUFF_MESSAGE = "XXX Not Buffering Causes Concurrency Issues XXX"
            self.logUtil.putF(BUFF_MESSAGE, self, self.commonStrings.CONSTRUCTOR)
        else:
            raise Exception("Buffering is disabled")
        self.setGameInputProcessor(Processor.getInstance())
        features = Features.getInstance()
        if features.isFeature(GameFeatureFactory.getInstance().CHEATING):
            self.isCheating = True
            self.cheatProcessor = CheatGameInputProcessor(self)
            self.gameKeyEventHandler.addListener(self.cheatProcessor)
        else:
            self.isCheating = False
            self.cheatProcessor = NoPlayerGameInput.getInstance()
        self.realEndGameProcessor = EndGameProcessor(self)
        self.setEndGameProcessor(Processor.getInstance())
        self.realStartIntermissionProcessor = StartIntermissionProcessor(self)
        self.startIntermissionProcessor = Processor.getInstance()
        self.setEndGameStatePaintable(EndGamePaintable(self))
        self.setEndGamePaintable(NullPaintable.getInstance())
        self.setIntermissionPaintable(NullPaintable.getInstance())
        self.getStartIntermissionInterface().setListener(self)
    

    @java_hints(enable="bool")
    def notifyIntermission(self, enable):
        from ab.org.allbinary.canvas.Processor import Processor
        from ab.org.allbinary.graphics.paint.NullPaintable import NullPaintable
        if enable:
            self.startIntermissionProcessor = self.realStartIntermissionProcessor
        else:
            self.startIntermissionProcessor = Processor.getInstance()
        if enable:
            self.setIntermissionPaintable(self.getStartIntermissionPaintable())
        else:
            self.setIntermissionPaintable(NullPaintable.getInstance())
    

    # throws Exception
    def mediaInit(self):
        from ab.org.allbinary.logic.communication.log.ForcedLogUtil import ForcedLogUtil
        ForcedLogUtil.log(self.commonStrings.NOT_IMPLEMENTED, self)
    

    # throws Exception
    @java_hints(abeClientInformation="AbeClientInformationInterface")
    def initConfigurable(self, abeClientInformation):
        from ab.org.allbinary.game.configuration.event.ChangedGameFeatureListener import ChangedGameFeatureListener
        from ab.org.allbinary.game.configuration.feature.Features import Features
        from ab.org.allbinary.game.configuration.feature.GameFeatureFactory import GameFeatureFactory
        from ab.org.allbinary.game.configuration.feature.SensorFeatureFactory import SensorFeatureFactory
        from ab.org.allbinary.game.init.GameInitializationUtil import GameInitializationUtil
        from ab.org.allbinary.game.resource.ResourceLoadingLevelFactory import ResourceLoadingLevelFactory
        from ab.org.allbinary.graphics.canvas.transition.progress.ProgressCanvas import ProgressCanvas
        from ab.org.allbinary.graphics.canvas.transition.progress.ProgressCanvasFactory import ProgressCanvasFactory
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        from ab.org.allbinary.logic.system.security.licensing.AbeClientInformationInterface import AbeClientInformationInterface
        with java_monitor(self.lockObject):
            progressCanvas = ProgressCanvasFactory.getInstance()
            progressCanvas.addNormalPortion(50, "Setting Configurables")
            GameInitializationUtil.getInstance().initGame(abeClientInformation, self, self.gameInitializationInterfaceFactoryInterface)
            gameFeatureFactory = GameFeatureFactory.getInstance()
            changedGameFeatureListener = ChangedGameFeatureListener.getInstance()
            if changedGameFeatureListener.isChangedFeature(gameFeatureFactory.SOUND):
                features = Features.getInstance()
                self.logUtil.putF(unicode(StringMaker().append("Sound Changing To: ").appendboolean(features.isFeature(gameFeatureFactory.SOUND))), self, "initConfigurable")
                self.mediaInit()
                changedGameFeatureListener.remove(gameFeatureFactory.SOUND)
            sensorFeatureFactory = SensorFeatureFactory.getInstance()
            if changedGameFeatureListener.isChangedFeature(sensorFeatureFactory.ORIENTATION_SENSORS) or changedGameFeatureListener.isChangedFeature(sensorFeatureFactory.NO_ORIENTATION) or changedGameFeatureListener.isChangedFeature(sensorFeatureFactory.SIMULATED_ORIENTATION_SENSORS):
                changedGameFeatureListener.remove(sensorFeatureFactory.NO_ORIENTATION)
                changedGameFeatureListener.remove(sensorFeatureFactory.ORIENTATION_SENSORS)
                changedGameFeatureListener.remove(sensorFeatureFactory.SIMULATED_ORIENTATION_SENSORS)
            resourceLoadingLevelFactory = ResourceLoadingLevelFactory.getInstance()
            self.loadResourceLoadingLevel(resourceLoadingLevelFactory.LOAD_GAME)
    

    # throws Exception
    @java_hints(abeClientInformation="AbeClientInformationInterface")
    def initApp(self, abeClientInformation):
        from ab.org.allbinary.logic.system.security.licensing.AbeClientInformationInterface import AbeClientInformationInterface
        self.initConfigurable(abeClientInformation)
        self.processorInit()
        self.sensorGameUpdateProcessor.process(self.gameLayerManager)
        self.sensorGameUpdateProcessor.sendNotifications(self.gameLayerManager)
        self.initTouch()
    

    # throws Exception
    def initTouch(self):
        from ab.org.allbinary.game.configuration.event.GameInitializedEvent import GameInitializedEvent
        from ab.org.allbinary.game.configuration.event.GameInitializedEventHandler import GameInitializedEventHandler
        from ab.org.allbinary.game.init.GameInitializationUtil import GameInitializationUtil
        from ab.org.allbinary.game.resource.ResourceLoadingLevelFactory import ResourceLoadingLevelFactory
        gameInitializedEvent = GameInitializationUtil.getInstance().EVENT
        resourceLoadingLevelFactory = ResourceLoadingLevelFactory.getInstance()
        gameInitializedEvent.setResourceLoadingLevel(resourceLoadingLevelFactory.LOAD_TOUCH)
        GameInitializedEventHandler.getInstance().fireEvent(gameInitializedEvent)
        self.touchButtonFactory.defaultList()
        self.updateTouch()
        self.postInitTouch()
    

    # throws Exception
    @java_hints(nextTouchInput="BaseTouchInput")
    def updateCurrentTouchInputFactory(self, nextTouchInput):
        from ab.org.allbinary.input.motion.button.BaseTouchInput import BaseTouchInput
        from ab.org.allbinary.logic.communication.log.PreLogUtil import PreLogUtil
        if nextTouchInput is not self.currentTouchInputFactory:
            self.currentTouchInputFactory = nextTouchInput
            PreLogUtil.put(unicode(self.currentTouchInputFactory), self, self.gameInputStrings.UDPATE_CURRENT_TOUCH_INPUT_FACTORY)
            self.touchButtonFactory.toggle(java_predicate(self, "isPaused"), self.currentTouchInputFactory.getList())
    

    # throws Exception
    def updateTouch(self):
        self.gameBehavior.updateTouch(self)
    

    # throws Exception
    def updateTouch2(self):
        from ab.org.allbinary.game.configuration.feature.Features import Features
        from ab.org.allbinary.graphics.paint.NullPaintable import NullPaintable
        features = Features.getInstance()
        if features.isFeature(self.touchFeatureFactory.AUTO_HIDE_SHOW_SCREEN_BUTTONS):
            if self.gameLayerManager.getGameInfo().getCurrentLevel() - self.getStartLevel() == 1:
                self.setTouchPaintableP(NullPaintable.getInstance())
    

    # throws Exception
    def postInitTouch(self):
        from ab.org.allbinary.input.motion.button.TouchButtonsPaintableFactory import TouchButtonsPaintableFactory
        self.setTouchButtonsPaintable(TouchButtonsPaintableFactory.getInstance(self.gameLayerManager.getForegroundBasicColor()))
        self.updateScreenButtonPaintable()
    

    @java_hints(cmdListener="CommandListener")
    def initCommands(self, cmdListener):
        from ab.javax.microedition.lcdui.CommandListener import CommandListener
        self.removeAllCommands()
        self.addCommands()
        self.setCommandListener(cmdListener)
    

    def addCommands(self):
        from ab.org.allbinary.J2MEUtil import J2MEUtil
        from ab.org.allbinary.debug.DebugFactory import DebugFactory
        from ab.org.allbinary.debug.NoDebug import NoDebug
        from ab.org.allbinary.game.commands.GameCommandsFactory import GameCommandsFactory
        from ab.org.allbinary.game.configuration.InGameFeatures import InGameFeatures
        from ab.org.allbinary.game.configuration.InGameOptionsForm import InGameOptionsForm
        from ab.org.allbinary.game.layer.SWTUtil import SWTUtil
        from ab.org.allbinary.graphics.displayable.command.MyCommandsFactory import MyCommandsFactory
        from ab.org.allbinary.input.motion.button.TouchScreenFactory import TouchScreenFactory
        from ab.org.allbinary.logic.system.os.OperatingSystemFactory import OperatingSystemFactory
        gameCommandsFactory = GameCommandsFactory.getInstance()
        myCommandsFactory = MyCommandsFactory.getInstance()
        if DebugFactory.getInstance() is not NoDebug.getInstance():
            self.addCommand(gameCommandsFactory.START_TRACE)
        self.addCommand(gameCommandsFactory.RESTART_COMMAND)
        self.addCommand(myCommandsFactory.PAUSE_COMMAND)
        self.addCommand(gameCommandsFactory.QUIT_COMMAND)
        isOverScan = java_predicate(OperatingSystemFactory.getInstance().getOperatingSystemInstance(), "isOverScan")
        if java_predicate(J2MEUtil, "isHTML"):
            pass
        elif SWTUtil.isSWT:
            pass
        elif not (isOverScan):
            if java_predicate(TouchScreenFactory.getInstance(), "isTouch") and java_predicate(InGameFeatures(), "isAny"):
                self.addCommand(InGameOptionsForm.DISPLAY)
            self.addCommand(gameCommandsFactory.SAVE)
            self.addCommand(gameCommandsFactory.DISPLAY_LOAD_FORM)
    

    @java_hints(item="Item")
    def itemStateChanged(self, item):
        from ab.javax.microedition.lcdui.ChoiceGroup import ChoiceGroup
        from ab.javax.microedition.lcdui.Item import Item
        from ab.org.allbinary.game.configuration.feature.GameFeatureUtil import GameFeatureUtil
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        try:
            itemLabel = item.getLabel()
            self.logUtil.putF(unicode(StringMaker().append(self.commonLabels.ITEM_LABEL).append(itemLabel)), self, "itemStateChanged")
            if isinstance(item, ChoiceGroup):
                gameFeatureUtil = GameFeatureUtil.getInstance()
                if gameFeatureUtil.isExclusive(itemLabel):
                    gameFeatureUtil.updateExclusiveForChoiceGroup(item)
                else:
                    gameFeatureUtil.updateMultiple(item)
            self.sensorGameUpdateProcessor.process(self.gameLayerManager)
            self.updateTouch()
            self.updateScreenButtonPaintable()
            self.sensorGameUpdateProcessor.sendNotifications(self.gameLayerManager)
        except (Exception, __import__('java.lang', fromlist=['Exception']).Exception) as e:
            self.logUtil.put(self.commonStrings.EXCEPTION, self, "itemStateChanged", e)
    

    # throws Exception
    def updateScreenButtonPaintable(self):
        self.gameBehavior.updateScreenButtonPaintable(self)
    

    def updateScreenButtonPaintable2(self):
        from ab.org.allbinary.game.configuration.feature.Features import Features
        from ab.org.allbinary.graphics.paint.NullPaintable import NullPaintable
        features = Features.getInstance()
        if features.isFeature(self.touchFeatureFactory.AUTO_HIDE_SHOW_SCREEN_BUTTONS):
            self.setTouchPaintableP(self.getTouchButtonsPaintable())
            self.setStartLevel(self.gameLayerManager.getGameInfo().getCurrentLevel())
        elif features.isFeature(self.touchFeatureFactory.SHOW_SCREEN_BUTTONS):
            self.setTouchPaintableP(self.getTouchButtonsPaintable())
        elif features.isFeature(self.touchFeatureFactory.HIDE_SCREEN_BUTTONS):
            self.setTouchPaintableP(NullPaintable.getInstance())
        else:
            self.setTouchPaintableP(NullPaintable.getInstance())
    

    def getLayerManager(self):
        from ab.org.allbinary.game.layer.AllBinaryGameLayerManager import AllBinaryGameLayerManager
        return self.gameLayerManager
    

    @java_hints(layerManager="AllBinaryGameLayerManager")
    def setLayerManager(self, layerManager):
        from ab.org.allbinary.game.layer.AllBinaryGameLayerManager import AllBinaryGameLayerManager
        self.gameLayerManager = layerManager
    

    def isGameOver(self):
        with java_monitor(self.lockObject):
            return self.gameOver
    

    @java_hints(gameOver="bool")
    def setGameOver(self, gameOver):
        with java_monitor(self.lockObject):
            self.gameOver = gameOver
    

    # throws Exception
    def processGameOver(self):
        from ab.org.allbinary.logic.communication.log.PreLogUtil import PreLogUtil
        PreLogUtil.put(self.commonStrings.START, self, self.gameStrings.SET_GAME_OVER)
        self.setGameOver(True)
        self.removePauseCommand()
        self.setGameState(self.gameStateFactory.SHOW_END_RESULT_GAME_STATE)
        self.setEndGamePaintable(self.getEndGameStatePaintable())
    

    def isHighScoreSubmitted(self):
        return self.highScoreSubmitted
    

    # throws Exception
    @java_hints(highScoreSubmitted="bool")
    def setHighScoreSubmitted(self, highScoreSubmitted):
        from ab.org.allbinary.game.score.NullHighScoresSingletonFactory import NullHighScoresSingletonFactory
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        self.highScoreSubmitted = highScoreSubmitted
        if highScoreSubmitted:
            self.highScoresHelper.setSelectedHighScores(NullHighScoresSingletonFactory.getInstance())
        self.logUtil.putF(unicode(StringMaker().append("isHighScoreSubmitted: ").appendboolean(highScoreSubmitted)), self, "setHighScoreSubmitted")
    

    def getGameState(self):
        from ab.org.allbinary.game.state.GameState import GameState
        return self.gameState
    

    # throws Exception
    @java_hints(gameState="GameState")
    def setGameState(self, gameState):
        from ab.org.allbinary.game.state.GameState import GameState
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        self.logUtil.putF(unicode(StringMaker().append(self.gameStrings.GAME_STATE).append(self.stringUtil.toString(gameState))), self, self.gameStrings.SET_GAME_STATE)
        self.gameState = gameState
        self.gameStateTimeHelper.setStartTimeTNT()
        self.updateEndGameProcessor()
        self.updateGameKeyEventProcessor()
        self.gameBehavior.setGameState(self)
    

    # throws Exception
    def updateGameState(self):
        from ab.org.allbinary.game.GameAdState import GameAdState
        gameAdState = self.gameAdStateFactory.getCurrentInstance()
        gameAdState.processAdState(self.gameState, self.gameLayerManager.getGameInfo().getGameType())
        if self.gameState is not self.gameStateFactory.PLAYING_GAME_STATE:
            gameAdState.processPageAdState()
    

    def updateGameKeyEventProcessor(self):
        if self.getGameState() is not self.gameStateFactory.PLAYING_GAME_STATE or self.isCheating:
            pass
        else:
            pass
    

    def removeAllGameKeyInputListenersOnBuild(self):
        self.removeAllGameKeyInputListeners()
    

    def removeAllGameKeyInputListeners(self):
        self.gameBehavior.removeAllGameKeyInputListeners(self)
    

    def removeAllGameKeyInputListeners2(self):
        from ab.org.allbinary.game.input.PlayerGameInput import PlayerGameInput
        self.logUtil.putF("Remove PlayerInput Listeners", self, "removeAllGameKeyInputListeners")
        for index in range((_jw if [_jw for _jw in (self.localPlayerGameInputList.size() - 1,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000), 0 - 1, -1):
            playerGameInput = self.localPlayerGameInputList.get(index)
            self.removeKeyInputListener(playerGameInput)
            playerGameInput.removeNonAIInputGameKeyEvents()
    

    @java_hints(playerGameInput="PlayerGameInput")
    def removeKeyInputListener(self, playerGameInput):
        from ab.org.allbinary.game.input.PlayerGameInput import PlayerGameInput
        self.gameKeyEventHandler.removeListener(playerGameInput)
    

    # throws Exception
    def updateEndGameProcessor(self):
        self.gameBehavior.updateEndGameProcessor(self)
    

    # throws Exception
    def updateEndGameProcessor2(self):
        from ab.org.allbinary.canvas.Processor import Processor
        if self.getGameState() is self.gameStateFactory.SHOW_END_RESULT_GAME_STATE or self.getGameState() is self.gameStateFactory.SHOW_HIGH_SCORE_GAME_STATE:
            self.setEndGameProcessor(self.realEndGameProcessor)
        else:
            self.setEndGameProcessor(Processor.getInstance())
    

    # throws Exception
    @java_hints(isPortion="bool")
    def buildGameInit(self, isPortion):
        pass
    

    # throws Exception
    def cleanupGame(self):
        from ab.org.allbinary.game.displayable.GameLevelDisplayChangeEventListenersFactory import GameLevelDisplayChangeEventListenersFactory
        from ab.org.allbinary.graphics.canvas.transition.progress.ProgressCanvas import ProgressCanvas
        from ab.org.allbinary.graphics.canvas.transition.progress.ProgressCanvasFactory import ProgressCanvasFactory
        self.logUtil.putF(self.commonStrings.START, self, self.commonStrings.CLEANUP)
        progressCanvas = ProgressCanvasFactory.getInstance()
        progressCanvas.addNormalPortion(10, "Cleaning Up")
        self.primaryPlayerQueue.clear()
        self.secondaryPlayerQueue.clear()
        GameLevelDisplayChangeEventListenersFactory.getInstance().clear()
    

    # throws Exception
    @java_hints(resourceLoadingLevel="ResourceLoadingLevel")
    def loadResourceLoadingLevel(self, resourceLoadingLevel):
        from ab.org.allbinary.game.configuration.event.GameInitializedEvent import GameInitializedEvent
        from ab.org.allbinary.game.configuration.event.GameInitializedEventHandler import GameInitializedEventHandler
        from ab.org.allbinary.game.init.GameInitializationUtil import GameInitializationUtil
        from ab.org.allbinary.game.resource.ResourceLoadingLevel import ResourceLoadingLevel
        gameInitializedEvent = GameInitializationUtil.getInstance().EVENT
        gameInitializedEvent.setResourceLoadingLevel(resourceLoadingLevel)
        GameInitializedEventHandler.getInstance().fireEvent(gameInitializedEvent)
    

    # throws Exception
    @java_hints(level="int")
    def loadResources(self, level):
        from ab.org.allbinary.game.configuration.event.GameInitializedEvent import GameInitializedEvent
        from ab.org.allbinary.game.configuration.event.GameInitializedEventHandler import GameInitializedEventHandler
        from ab.org.allbinary.game.init.GameInitializationUtil import GameInitializationUtil
        gameInitializedEvent = GameInitializationUtil.getInstance().EVENT
        gameInitializedEvent.setLevel(level)
        GameInitializedEventHandler.getInstance().fireEvent(gameInitializedEvent)
    

    # throws Exception
    def updateColor(self):
        pass
    

    # throws Exception
    @java_hints(portion="int")
    def buildGame(self, portion):
        from ab.javax.microedition.lcdui.NullCommandListener import NullCommandListener
        from ab.org.allbinary.game.configuration.feature.Features import Features
        from ab.org.allbinary.game.configuration.feature.InputFeatureFactory import InputFeatureFactory
        from ab.org.allbinary.game.configuration.feature.MainFeatureFactory import MainFeatureFactory
        from ab.org.allbinary.graphics.canvas.transition.progress.ProgressCanvas import ProgressCanvas
        from ab.org.allbinary.graphics.canvas.transition.progress.ProgressCanvasFactory import ProgressCanvasFactory
        from ab.org.allbinary.graphics.paint.NullPaintable import NullPaintable
        self.screenCapture.endRecording()
        self.screenCapture.startRecording()
        progressCanvas = ProgressCanvasFactory.getInstance()
        features = Features.getInstance()
        progressCanvas.addNormalPortion(portion, "Generic Build")
        self.removeAllGameKeyInputListenersOnBuild()
        self.updateTouch()
        progressCanvas.addNormalPortion(portion, "High Scores")
        self.highScoresFactoryInterface.fetchHighScores(self.gameLayerManager.getGameInfo(), self.highScoresHelper)
        self.setHighScoresPaintable(NullPaintable.getInstance())
        progressCanvas.addNormalPortion(portion, "Finishing.")
        self.getEndGameInfoP().update(self.getLayerManager().getGameInfo(), self)
        self.isSingleKeyRepeatableProcessing = features.isFeature(InputFeatureFactory.getInstance().SINGLE_KEY_REPEAT_PRESS)
        self.setGameOver(False)
        progressCanvas.addNormalPortion(portion, "Finishing..")
        self.updateColor()
        self.getStartIntermissionPaintable().update()
        if not (java_predicate(self, "isRunningInAnotherThread")):
            return
        progressCanvas.addNormalPortion(portion, "Finishing...")
        if java_predicate(self, "isMainCanvas") or not (java_predicate(self, "isInitialized")):
            if features.isFeature(MainFeatureFactory.getInstance().LOAD_ONDEMAND):
                if self.getCustomCommandListener() is not None:
                    progressCanvas.end()
            else:
                progressCanvas.end()
            self.setInitialized(True)
        if self.getCustomCommandListener() is NullCommandListener.NULL_COMMAND_LISTENER:
            self.logUtil.putF("Show Game Paintable in DemoCanvas Thread", self, self.BUILD_GAME)
            self.gameCanvasStartListener.showGamePaintable()
        else:
            self.logUtil.putF("No GameCanvasStartListener", self, self.BUILD_GAME)
        self.colorFillPaintable.setBasicColorP(self.gameLayerManager.getBackgroundBasicColor())
        self.gameBehavior.buildGame(self)
    

    def buildGame2(self):
        from ab.org.allbinary.game.input.PlayerGameInput import PlayerGameInput
        from ab.org.allbinary.logic.communication.log.PreLogUtil import PreLogUtil
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        PreLogUtil.put(unicode(StringMaker().append(self.gameInputStrings.ENABLE_PLAYER_GAME_INPUTS).appendint(self.localPlayerGameInputList.size())), self, self.BUILD_GAME)
        playerGameInput = None
        for index in range((_jw if [_jw for _jw in (self.localPlayerGameInputList.size() - 1,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000), 0 - 1, -1):
            playerGameInput = self.localPlayerGameInputList.get(index)
            PreLogUtil.put(unicode(StringMaker().append(self.gameInputStrings.ENABLE_PLAYER_GAME_INPUT).append(unicode(playerGameInput))), self, self.BUILD_GAME)
            playerGameInput.removeNonAIInputGameKeyEvents()
            self.addKeyInputListener(playerGameInput)
    

    @java_hints(playerGameInput="PlayerGameInput")
    def addKeyInputListener(self, playerGameInput):
        from ab.org.allbinary.game.input.PlayerGameInput import PlayerGameInput
        from ab.org.allbinary.game.input.event.GameKeyEventHandler import GameKeyEventHandler
        GameKeyEventHandler.getInstance().addListenerForPlayer(playerGameInput, playerGameInput.getPlayerInputId())
    

    @java_hints(gameCanvasStartListener="DemoPaintableInterface")
    def setGameCanvasStartListener(self, gameCanvasStartListener):
        self.gameCanvasStartListener = gameCanvasStartListener
    

    # throws Exception
    def loadState(self):
        from ab.org.allbinary.game.GameInfo import GameInfo
        from ab.org.allbinary.util.ABHashtable import ABHashtable
        self.logUtil.putF(self.commonStrings.START, self, self.commonStrings.LOAD)
        hashtable = self.getLoadStateHashtable()
        if hashtable is not None and hashtable.size() > 0:
            levelAsString = hashtable.get(GameInfo.LEVEL_NAME)
            level = int(int(levelAsString))
            gameInfo = self.gameLayerManager.getGameInfo()
            gameInfo.setCurrentLevel(level)
    

    # throws Exception
    def getLoadStateHashtable(self):
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        from ab.org.allbinary.util.ABHashtable import ABHashtable
        self.logUtil.putF(unicode(StringMaker().append(self.commonLabels.START_LABEL).append(self.stringUtil.toString(self.hashtable))), self, "getLoadStateHashtable")
        return self.hashtable
    

    @java_hints(hashtable="ABHashtable[object, object]")
    def setLoadStateHashtable(self, hashtable):
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        from ab.org.allbinary.util.ABHashtable import ABHashtable
        self.logUtil.putF(unicode(StringMaker().append(self.commonLabels.START_LABEL).append(self.stringUtil.toString(hashtable))), self, "setLoadStateHashtable")
        self.hashtable = hashtable
    

    def getCurrentStateHashtable(self):
        from ab.org.allbinary.game.GameInfo import GameInfo
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        from ab.org.allbinary.util.ABHashtable import ABHashtable
        hashtable = self.stdUtil.createHashtable()
        level = self.gameLayerManager.getGameInfo().getCurrentLevel()
        hashtable.put(GameInfo.LEVEL_NAME, java_str(level))
        self.logUtil.putF(unicode(StringMaker().append("End: ").append(self.stringUtil.toString(hashtable))), self, "getCurrentStateHashtable")
        return hashtable
    

    @java_hints(graphics="Graphics")
    def paintGameOver(self, graphics):
        from ab.javax.microedition.lcdui.Graphics import Graphics
        from ab.org.allbinary.logic.communication.log.ForcedLogUtil import ForcedLogUtil
        ForcedLogUtil.log(self.commonStrings.NOT_IMPLEMENTED, self)
    

    @java_hints(graphics="Graphics")
    def draw(self, graphics):
        from ab.javax.microedition.lcdui.Graphics import Graphics
        self.colorFillPaintable.paint(graphics)
        self.basicSetColorUtil.setBasicColorP(graphics, self.gameLayerManager.getForegroundBasicColor())
        self.gameSpecificPaintable.paint(graphics)
    

    @java_hints(graphics="Graphics")
    def clear(self, graphics):
        from ab.javax.microedition.lcdui.Graphics import Graphics
        self.colorFillPaintable.paint(graphics)
    

    @java_hints(graphics="Graphics")
    def paint(self, graphics):
        from ab.javax.microedition.lcdui.Graphics import Graphics
        self.myFontProcessor.process(graphics)
        self.baseGameStatistics.nextRefresh()
        self.draw(graphics)
        self.menuPaintable.paint(graphics)
        self.progressPaintable.paint(graphics)
    

    @java_hints(graphics="Graphics")
    def paintThreed(self, graphics):
        from ab.javax.microedition.lcdui.Graphics import Graphics
        pass
    

    # throws Exception
    def processEndLevelIntermissionGameState(self):
        pass
    

    @java_hints(graphics="Graphics")
    def nonBotPaint(self, graphics):
        from ab.javax.microedition.lcdui.Graphics import Graphics
        self.endGamePaintable.paint(graphics)
        self.intermissionPaintable.paint(graphics)
        self.paintIntermission(graphics)
        self.touchPaintable.paint(graphics)
    

    @java_hints(graphics="Graphics")
    def paintIntermission(self, graphics):
        from ab.javax.microedition.lcdui.Graphics import Graphics
        pass
    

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
        self.inputProcessor.keyPressedByDevice(keyCode, deviceId)
    

    @java_hints(keyCode="int", deviceId="int")
    def keyRepeatedByDevice(self, keyCode, deviceId):
        if self.isSingleKeyRepeatableProcessing:
            self.inputProcessor.keyPressedByDevice(keyCode, deviceId)
    

    @java_hints(keyCode="int", deviceId="int")
    def keyReleasedByDevice(self, keyCode, deviceId):
        self.inputProcessor.keyReleasedByDevice(self, keyCode, deviceId)
    

    # throws Exception
    @java_hints(keyCode="int", deviceId="int", repeated="bool")
    def handleRawKey(self, keyCode, deviceId, repeated):
        pass
    

    @java_hints(isProgress="bool")
    def endProgress(self, isProgress):
        from ab.org.allbinary.graphics.canvas.transition.progress.ProgressCanvas import ProgressCanvas
        from ab.org.allbinary.graphics.canvas.transition.progress.ProgressCanvasFactory import ProgressCanvasFactory
        from ab.org.allbinary.graphics.displayable.command.MyCommandsFactory import MyCommandsFactory
        portion = 30
        if isProgress and java_predicate(self, "isMainCanvas"):
            myCommandsFactory = MyCommandsFactory.getInstance()
            progressCanvas = ProgressCanvasFactory.getInstance()
            progressCanvas.start()
            self.getCustomCommandListener().commandAction(myCommandsFactory.SET_DISPLAYABLE, progressCanvas)
            portion = 4
        return portion
    

    # throws Exception
    def processPlayingGame(self):
        self.cheatProcessor.update()
        self.sensorGameUpdateProcessor.getInputSensor().update()
        self.gameInputProcessor.process()
        self.gameLayerManager.process()
        self.startIntermissionProcessor.process()
    

    # throws Exception
    def threadInit(self):
        pass
    

    # throws Exception
    def processGame(self):
        from ab.org.allbinary.media.audio.AllBinaryMediaManager import AllBinaryMediaManager
        java_super_call(super(AllBinaryGameCanvas, self), "process")
        if AllBinaryMediaManager.update():
            if not (self.primaryPlayerQueue.process()):
                self.secondaryPlayerQueue.process()
        self.mainStateProcessor.process()
        self.menuInputProcessor.processInputList()
        self.endGameProcessor.process()
        self.baseGameStatistics.nextFrame()
    

    def notifyDonePainting(self):
        with java_monitor(self.lockObject):
            self.threadObjectUtil.notifyObject(self.lockObject)
    

    # throws Exception
    def shouldWait(self):
        from ab.org.allbinary.AndroidUtil import AndroidUtil
        from ab.org.allbinary.game.configuration.feature.Features import Features
        from ab.org.allbinary.image.opengles.OpenGLImageSpecificFactory import OpenGLImageSpecificFactory
        features = Features.getInstance()
        if java_predicate(AndroidUtil, "isAndroid"):
            pass
        elif features.isFeature(self.openGLFeatureFactory.OPENGL_2D):
            pass
        else:
            if features.isDefault(self.openGLFeatureFactory.OPENGL):
                openGLImageSpecificFactory = OpenGLImageSpecificFactory.getInstance()
                while openGLImageSpecificFactory.updating:
                    time.sleep((self.YIELD_SLEEP) / 1000)
    

    def run(self):
        from ab.javax.microedition.lcdui.NullCommandListener import NullCommandListener
        from ab.org.allbinary.game.GameAdState import GameAdState
        from ab.org.allbinary.graphics.canvas.transition.progress.ProgressCanvas import ProgressCanvas
        from ab.org.allbinary.graphics.canvas.transition.progress.ProgressCanvasFactory import ProgressCanvasFactory
        try:
            self.logUtil.putF(self.commonStrings.START_RUNNABLE, self, self.commonStrings.RUN)
            progressCanvas = ProgressCanvasFactory.getInstance()
            progressCanvas.addNormalPortion(50, "Game Thread")
            self.setCurrentThread()
            self.setRunning(True)
            if self.getCustomCommandListener() is NullCommandListener.NULL_COMMAND_LISTENER:
                time.sleep((self.YIELD_SLEEP) / 1000)
            self.shouldWait()
            self.threadInit()
            if self.getCustomCommandListener() is NullCommandListener.NULL_COMMAND_LISTENER:
                time.sleep((self.YIELD_SLEEP) / 1000)
            self.open()
            gameAdState = self.gameAdStateFactory.getCurrentInstance()
            gameAdState.init()
            gameAdState.setGameIsReady(True)
            self.gameBehavior.run(self)
            self.logUtil.putF(self.commonStrings.END_RUNNABLE, self, self.commonStrings.RUN)
        except (Exception, __import__('java.lang', fromlist=['Exception']).Exception) as e:
            self.logUtil.put(self.commonStrings.EXCEPTION, self, self.commonStrings.RUN, e)
    

    # throws Exception
    def run2(self):
        from ab.org.allbinary.J2MEUtil import J2MEUtil
        from ab.org.allbinary.game.configuration.feature.Features import Features
        from ab.org.allbinary.graphics.GraphicsStrings import GraphicsStrings
        from ab.org.allbinary.graphics.opengles.CurrentDisplayableFactory import CurrentDisplayableFactory
        from ab.org.allbinary.graphics.opengles.OpenGLThreadUtil import OpenGLThreadUtil
        features = Features.getInstance()
        if features.isDefault(self.openGLFeatureFactory.OPENGL_AS_GAME_THREAD) or java_predicate(J2MEUtil, "isHTML"):
            if features.isDefault(self.openGLFeatureFactory.OPENGL_AS_GAME_THREAD):
                self.logUtil.putF(self.openGLFeatureFactory.OPENGL_AS_GAME_THREAD.getName(), self, self.commonStrings.RUN)
            if java_predicate(J2MEUtil, "isHTML"):
                self.logUtil.putF(GraphicsStrings.getInstance().HTML, self, self.commonStrings.RUN)
            currentDisplayableFactory = CurrentDisplayableFactory.getInstance()
            currentDisplayableFactory.setRunnable(self.gameRunnable)
            currentDisplayableFactory.setDisplayable(self)
            OpenGLThreadUtil.getInstance().onResume()
        elif features.isDefault(self.openGLFeatureFactory.OPENGL_AND_GAME_HAVE_DIFFERENT_THREADS):
            self.logUtil.putF(self.openGLFeatureFactory.OPENGL_AND_GAME_HAVE_DIFFERENT_THREADS.getName(), self, self.commonStrings.RUN)
            OpenGLThreadUtil.getInstance().onResume()
            while java_predicate(self, "isRunning"):
                self.run3()
            self.end()
        else:
            self.logUtil.putF("this thread", self, self.commonStrings.RUN)
            while java_predicate(self, "isRunning"):
                self.run3()
            self.end()
    

    # throws Exception
    def run3(self):
        self.loopTimeHelper.setStartTime(self.gameTickTimeDelayHelper.setStartTime())
        self.gameTickDisplayInfoSingleton.update()
        self.processGame()
        self.processLoopSleep()
    

    @java_hints(running="bool")
    def setRunning(self, running):
        from ab.org.allbinary.game.configuration.feature.Features import Features
        from ab.org.allbinary.game.layer.SWTUtil import SWTUtil
        from ab.org.allbinary.graphics.opengles.CurrentDisplayableFactory import CurrentDisplayableFactory
        java_super_call(super(AllBinaryGameCanvas, self), "setRunning", running)
        try:
            features = Features.getInstance()
            if running:
                pass
            else:
                if features.isDefault(self.openGLFeatureFactory.OPENGL) or SWTUtil.isSWT:
                    if self.gameLayerManager.getGameInfo().getGameType() is not self.gameTypeFactory.BOT:
                        currentDisplayableFactory = CurrentDisplayableFactory.getInstance()
                        currentDisplayableFactory.clearRunnable()
                    self.end()
        except (Exception, __import__('java.lang', fromlist=['Exception']).Exception) as e:
            self.logUtil.put(self.commonStrings.EXCEPTION, self, self.SET_RUNNING, e)
    

    # throws Exception
    def end(self):
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        from ab.org.allbinary.string.CommonSeps import CommonSeps
        self.screenCapture.endRecording()
        self.baseGameStatistics.add(unicode(StringMaker().append(unicode(self.baseGameStatistics)).append(CommonSeps.getInstance().NEW_LINE)))
        self.baseGameStatistics.init()
        self.gameKeyEventHandler.removeListener(self.cheatProcessor)
        self.close()
        self.removeAllGameKeyInputListeners()
        self.endGameThread()
    

    # throws Exception
    def endGameThread(self):
        from ab.org.allbinary.game.GameAdState import GameAdState
        from ab.org.allbinary.game.displayable.GameLevelDisplayChangeEventListenersFactory import GameLevelDisplayChangeEventListenersFactory
        from ab.org.allbinary.graphics.displayable.event.DisplayChangeEventHandler import DisplayChangeEventHandler
        DisplayChangeEventHandler.getInstance().removeListener(self)
        GameLevelDisplayChangeEventListenersFactory.getInstance().clear()
        gameAdState = self.gameAdStateFactory.getCurrentInstance()
        gameAdState.notPlayingAdState()
    

    @java_hints(score="long")
    def createHighScore(self, score):
        from ab.org.allbinary.game.GameInfo import GameInfo
        from ab.org.allbinary.game.PlayerTypesFactory import PlayerTypesFactory
        from ab.org.allbinary.game.score.HighScore import HighScore
        gameInfo = self.gameLayerManager.getGameInfo()
        return HighScore(0, "NONE", GameInfo(gameInfo.getGameType(), gameInfo.getGameMode(), PlayerTypesFactory.getInstance().PLAYER_TYPE_ONE, 0, 0), score)
    

    # throws Exception
    @java_hints(abeClientInformation="AbeClientInformationInterface", name="str", score="long", autoSubmit="bool", isLast="bool")
    def setHighScore(self, abeClientInformation, name, score, autoSubmit, isLast):
        from ab.org.allbinary.logic.system.security.licensing.AbeClientInformationInterface import AbeClientInformationInterface
        self.gameBehavior.setHighScore(abeClientInformation, self, name, score, autoSubmit, isLast)
    

    # throws Exception
    @java_hints(abeClientInformation="AbeClientInformationInterface", name="str", score="long", autoSubmit="bool", isLast="bool")
    def setHighScore2(self, abeClientInformation, name, score, autoSubmit, isLast):
        from ab.org.allbinary.game.displayable.canvas.SaveHighScoreRunnable import SaveHighScoreRunnable
        from ab.org.allbinary.game.commands.GameCommandsFactory import GameCommandsFactory
        from ab.org.allbinary.game.score.HighScore import HighScore
        from ab.org.allbinary.game.score.displayable.HighScoreTextBox import HighScoreTextBox
        from ab.org.allbinary.logic.system.security.licensing.AbeClientInformationInterface import AbeClientInformationInterface
        from ab.org.allbinary.thread.SecondaryThreadPool import SecondaryThreadPool
        highScore = self.createHighScore(score)
        textBox = HighScoreTextBox(self.highScoresFactoryInterface, self.highScoresHelper, abeClientInformation, self.gameLayerManager.getGameInfo(), self.getCustomCommandListener(), name, highScore, self.gameLayerManager.getBackgroundBasicColor(), self.gameLayerManager.getForegroundBasicColor())
        if isLast:
            self.getCustomCommandListener().commandAction(GameCommandsFactory.getInstance().SET_MENU_DISPLAYABLE, textBox)
        if autoSubmit:
            SecondaryThreadPool.getInstance().runTask(SaveHighScoreRunnable(isLast, textBox))
    

    def getGameStateTimeHelper(self):
        from ab.org.allbinary.time.TimeDelayHelper import TimeDelayHelper
        return self.gameStateTimeHelper
    

    @java_hints(initialized="bool")
    def setInitialized(self, initialized):
        self.initialized = initialized
    

    def isInitialized(self):
        return self.initialized
    

    def getSourceId(self):
        return AllBinaryGameCanvas.id
    

    @java_hints(paintable="PaintableInterface")
    def setProgressPaintable(self, paintable):
        from ab.org.allbinary.graphics.paint.PaintableInterface import PaintableInterface
        self.progressPaintable = paintable
    

    def getStartIntermissionInterface(self):
        from ab.org.allbinary.game.IntermissionInterface import IntermissionInterface
        return self.startIntermissionInterface
    

    def getEndLevelIntermissionInterface(self):
        from ab.org.allbinary.game.IntermissionInterface import IntermissionInterface
        return self.endLevelIntermissionInterface
    

    @java_hints(paintable="Paintable")
    def setTouchPaintableP(self, paintable):
        from ab.org.allbinary.graphics.paint.Paintable import Paintable
        self.touchPaintable = paintable
    

    def getTouchPaintableP(self):
        from ab.org.allbinary.graphics.paint.Paintable import Paintable
        return self.touchPaintable
    

    @java_hints(endGamePaintable="Paintable")
    def setEndGamePaintable(self, endGamePaintable):
        from ab.org.allbinary.graphics.paint.Paintable import Paintable
        self.endGamePaintable = endGamePaintable
    

    def getEndGamePaintable(self):
        from ab.org.allbinary.graphics.paint.Paintable import Paintable
        return self.endGamePaintable
    

    @java_hints(intermissionPaintable="Paintable")
    def setIntermissionPaintable(self, intermissionPaintable):
        from ab.org.allbinary.graphics.paint.Paintable import Paintable
        self.intermissionPaintable = intermissionPaintable
    

    def getIntermissionPaintable(self):
        from ab.org.allbinary.graphics.paint.Paintable import Paintable
        return self.intermissionPaintable
    

    def getEndGameInfoP(self):
        return self.endGameInfo
    

    @java_hints(highScoresPaintable="Paintable")
    def setHighScoresPaintable(self, highScoresPaintable):
        from ab.org.allbinary.graphics.paint.Paintable import Paintable
        self.highScoresPaintable = highScoresPaintable
    

    def getHighScoresPaintable(self):
        from ab.org.allbinary.graphics.paint.Paintable import Paintable
        return self.highScoresPaintable
    

    def getRealHighScoresPaintable(self):
        from ab.org.allbinary.game.score.HighScoresPaintable import HighScoresPaintable
        return self.realHighScoresPaintable
    

    def clearPlayerGameInputList(self):
        from ab.org.allbinary.game.input.PlayerGameInput import PlayerGameInput
        playerGameInput = None
        for index in range((_jw if [_jw for _jw in (self.localPlayerGameInputList.size() - 1,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000), 0 - 1, -1):
            playerGameInput = self.localPlayerGameInputList.get(index)
            self.gameKeyEventHandler.removeListener(playerGameInput)
        self.localPlayerGameInputList.clear()
    

    @java_hints(playerGameInput="PlayerGameInput")
    def addPlayerGameInput(self, playerGameInput):
        from ab.org.allbinary.game.input.PlayerGameInput import PlayerGameInput
        self.localPlayerGameInputList.add(playerGameInput)
    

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
    

    def getStartLevel(self):
        return self.startLevel
    

    @java_hints(startLevel="int")
    def setStartLevel(self, startLevel):
        self.startLevel = startLevel
    

    @java_hints(touchButtonsPaintable="Paintable")
    def setTouchButtonsPaintable(self, touchButtonsPaintable):
        from ab.org.allbinary.graphics.paint.Paintable import Paintable
        self.touchButtonsPaintable = touchButtonsPaintable
    

    def getTouchButtonsPaintable(self):
        from ab.org.allbinary.graphics.paint.Paintable import Paintable
        return self.touchButtonsPaintable
    

    @java_hints(gameInputProcessor="Processor")
    def setGameInputProcessor(self, gameInputProcessor):
        from ab.org.allbinary.canvas.Processor import Processor
        self.gameInputProcessor = gameInputProcessor
    

    def getGameInputProcessor(self):
        from ab.org.allbinary.canvas.Processor import Processor
        return self.gameInputProcessor
    

    @java_hints(endGameProcessor="Processor")
    def setEndGameProcessor(self, endGameProcessor):
        from ab.org.allbinary.canvas.Processor import Processor
        self.endGameProcessor = endGameProcessor
    

    def getEndGameProcessor(self):
        from ab.org.allbinary.canvas.Processor import Processor
        return self.endGameProcessor
    

    @java_hints(endGameStatePaintable="Paintable")
    def setEndGameStatePaintable(self, endGameStatePaintable):
        from ab.org.allbinary.graphics.paint.Paintable import Paintable
        self.endGameStatePaintable = endGameStatePaintable
    

    def getEndGameStatePaintable(self):
        from ab.org.allbinary.graphics.paint.Paintable import Paintable
        return self.endGameStatePaintable
    

    @java_hints(nonBotPaintable="Paintable")
    def setNonBotPaintableP(self, nonBotPaintable):
        from ab.org.allbinary.graphics.paint.Paintable import Paintable
        self.nonBotPaintable = nonBotPaintable
    

    def getNonBotPaintableP(self):
        from ab.org.allbinary.graphics.paint.Paintable import Paintable
        return self.nonBotPaintable
    

    @java_hints(startIntermissionPaintable="InitUpdatePaintable")
    def setStartIntermissionPaintable(self, startIntermissionPaintable):
        from ab.org.allbinary.graphics.paint.InitUpdatePaintable import InitUpdatePaintable
        self.startIntermissionPaintable = startIntermissionPaintable
    

    def getStartIntermissionPaintable(self):
        from ab.org.allbinary.graphics.paint.InitUpdatePaintable import InitUpdatePaintable
        return self.startIntermissionPaintable
    

    @java_hints(mainStateProcessor="Processor")
    def setMainStateProcessor(self, mainStateProcessor):
        from ab.org.allbinary.canvas.Processor import Processor
        self.mainStateProcessor = mainStateProcessor
    

    def getMainStateProcessor(self):
        from ab.org.allbinary.canvas.Processor import Processor
        return self.mainStateProcessor
    

    @java_hints(processGameProcessor="Processor")
    def setProcessGameProcessor(self, processGameProcessor):
        from ab.org.allbinary.canvas.Processor import Processor
        self.processGameProcessor = processGameProcessor
    

    def getProcessGameProcessor(self):
        from ab.org.allbinary.canvas.Processor import Processor
        return self.processGameProcessor
    

    @java_hints(openMenuPaintable="Paintable")
    def setOpenMenuPaintable(self, openMenuPaintable):
        from ab.org.allbinary.graphics.paint.Paintable import Paintable
        self.openMenuPaintable = openMenuPaintable
    

    def getOpenMenuPaintable(self):
        from ab.org.allbinary.graphics.paint.Paintable import Paintable
        return self.openMenuPaintable
    

    @java_hints(popupMenuInputProcessor="BasicMenuInputProcessor")
    def setPopupMenuInputProcessor(self, popupMenuInputProcessor):
        self.popupMenuInputProcessor = popupMenuInputProcessor
    

    def getPopupMenuInputProcessor(self):
        return self.popupMenuInputProcessor
    

    def getSensorGameUpdateProcessor(self):
        from ab.org.allbinary.input.gyro.SensorGameUpdateProcessor import SensorGameUpdateProcessor
        return self.sensorGameUpdateProcessor
    

    def getRawGameInputProcessor(self):
        from ab.org.allbinary.game.input.InputProcessor import InputProcessor
        return self.rawGameInputProcessor
    

    def getRawInputProcessor(self):
        from ab.org.allbinary.game.input.InputProcessor import InputProcessor
        return self.rawInputProcessor
    

    @java_hints(inputProcessor="InputProcessor")
    def setInputProcessor(self, inputProcessor):
        from ab.org.allbinary.game.input.InputProcessor import InputProcessor
        self.inputProcessor = inputProcessor
    

    def getInputProcessor(self):
        from ab.org.allbinary.game.input.InputProcessor import InputProcessor
        return self.inputProcessor
    

    @java_hints(menuPaintable="Paintable")
    def setMenuPaintable(self, menuPaintable):
        from ab.org.allbinary.graphics.paint.Paintable import Paintable
        self.menuPaintable = menuPaintable
    

    def getMenuPaintable(self):
        from ab.org.allbinary.graphics.paint.Paintable import Paintable
        return self.menuPaintable
    

    @java_hints(formPaintable="Paintable")
    def setFormPaintable(self, formPaintable):
        from ab.org.allbinary.graphics.paint.Paintable import Paintable
        self.formPaintable = formPaintable
    

    def getFormPaintable(self):
        from ab.org.allbinary.graphics.paint.Paintable import Paintable
        return self.formPaintable
    

    @java_hints(gameSpecificPaintable="Paintable")
    def setGameSpecificPaintableP(self, gameSpecificPaintable):
        from ab.org.allbinary.graphics.paint.Paintable import Paintable
        self.gameSpecificPaintable = gameSpecificPaintable
    

    def getGameSpecificPaintableP(self):
        from ab.org.allbinary.graphics.paint.Paintable import Paintable
        return self.gameSpecificPaintable
    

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
    

    def getType(self):
        return AllBinaryGameCanvas.TYPE
    

    def getTitle(self):
        return java_super_call(super(AllBinaryGameCanvas, self), "getTitle")
    

    def isPaused(self):
        return java_super_call(super(AllBinaryGameCanvas, self), "isPaused")
# from javax.microedition.lcdui.ChoiceGroup import ChoiceGroup
# from javax.microedition.lcdui.CommandListener import CommandListener
# from javax.microedition.lcdui.Font import Font
# from javax.microedition.lcdui.Graphics import Graphics
# from javax.microedition.lcdui.Item import Item
# from javax.microedition.lcdui.NullCommandListener import NullCommandListener
# from org.allbinary.AndroidUtil import AndroidUtil
# from org.allbinary.J2MEUtil import J2MEUtil
# from org.allbinary.business.advertisement.GameAdStateFactory import GameAdStateFactory
# from org.allbinary.canvas.BaseGameStatistics import BaseGameStatistics
# from org.allbinary.canvas.GameStatisticsFactory import GameStatisticsFactory
# from org.allbinary.canvas.Processor import Processor
# from org.allbinary.debug.DebugFactory import DebugFactory
# from org.allbinary.debug.NoDebug import NoDebug
# from org.allbinary.game.GameAdState import GameAdState
# from org.allbinary.game.GameInfo import GameInfo
# from org.allbinary.game.GameStrings import GameStrings
# from org.allbinary.game.GameTypeFactory import GameTypeFactory
# from org.allbinary.game.Intermission import Intermission
# from org.allbinary.game.IntermissionInterface import IntermissionInterface
# from org.allbinary.game.PlayerTypesFactory import PlayerTypesFactory
# from org.allbinary.game.commands.GameCommandsFactory import GameCommandsFactory
# from org.allbinary.game.configuration.InGameFeatures import InGameFeatures
# from org.allbinary.game.configuration.InGameOptionsForm import InGameOptionsForm
# from org.allbinary.game.configuration.event.ChangedGameFeatureListener import ChangedGameFeatureListener
# from org.allbinary.game.configuration.event.GameInitializedEvent import GameInitializedEvent
# from org.allbinary.game.configuration.event.GameInitializedEventHandler import GameInitializedEventHandler
# from org.allbinary.game.configuration.feature.Features import Features
# from org.allbinary.game.configuration.feature.GameFeatureFactory import GameFeatureFactory
# from org.allbinary.game.configuration.feature.GameFeatureUtil import GameFeatureUtil
# from org.allbinary.game.configuration.feature.InputFeatureFactory import InputFeatureFactory
# from org.allbinary.game.configuration.feature.MainFeatureFactory import MainFeatureFactory
# from org.allbinary.game.configuration.feature.SensorFeatureFactory import SensorFeatureFactory
# from org.allbinary.game.configuration.feature.TouchFeatureFactory import TouchFeatureFactory
# from org.allbinary.game.displayable.GameLevelDisplayChangeEventListenersFactory import GameLevelDisplayChangeEventListenersFactory
# from org.allbinary.game.init.BasicBuildGameInitializerFactory import BasicBuildGameInitializerFactory
# from org.allbinary.game.init.GameInitializationUtil import GameInitializationUtil
# from org.allbinary.game.input.GameInputStrings import GameInputStrings
# from org.allbinary.game.input.InputProcessor import InputProcessor
# from org.allbinary.game.input.NoPlayerGameInput import NoPlayerGameInput
# from org.allbinary.game.input.PlayerGameInput import PlayerGameInput
# from org.allbinary.game.input.event.GameKeyEventHandler import GameKeyEventHandler
# from org.allbinary.game.layer.AllBinaryGameLayerManager import AllBinaryGameLayerManager
# from org.allbinary.game.layer.SWTUtil import SWTUtil
# from org.allbinary.game.paint.ColorFillBasePaintable import ColorFillBasePaintable
# from org.allbinary.game.paint.ColorFillPaintableFactory import ColorFillPaintableFactory
# from org.allbinary.game.resource.ResourceLoadingLevel import ResourceLoadingLevel
# from org.allbinary.game.resource.ResourceLoadingLevelFactory import ResourceLoadingLevelFactory
# from org.allbinary.game.score.HighScore import HighScore
# from org.allbinary.game.score.HighScoresHelperBaseInterface import HighScoresHelperBaseInterface
# from org.allbinary.game.score.HighScoresFactoryInterface import HighScoresFactoryInterface
# from org.allbinary.game.score.HighScoresPaintable import HighScoresPaintable
# from org.allbinary.game.score.NullHighScoresSingletonFactory import NullHighScoresSingletonFactory
# from org.allbinary.game.score.displayable.HighScoreTextBox import HighScoreTextBox
# from org.allbinary.game.state.GameState import GameState
# from org.allbinary.game.state.GameStateFactory import GameStateFactory
# from org.allbinary.graphics.GraphicsStrings import GraphicsStrings
# from org.allbinary.graphics.Rectangle import Rectangle
# from org.allbinary.graphics.ScreenCapture import ScreenCapture
# from org.allbinary.graphics.ScreenCaptureFactory import ScreenCaptureFactory
# from org.allbinary.graphics.canvas.transition.progress.ProgressCanvas import ProgressCanvas
# from org.allbinary.graphics.canvas.transition.progress.ProgressCanvasFactory import ProgressCanvasFactory
# from org.allbinary.graphics.color.BasicColorFactory import BasicColorFactory
# from org.allbinary.graphics.color.BasicColorSetUtil import BasicColorSetUtil
# from org.allbinary.graphics.displayable.CanvasStrings import CanvasStrings
# from org.allbinary.graphics.displayable.DisplayInfoSingleton import DisplayInfoSingleton
# from org.allbinary.graphics.displayable.GameTickDisplayInfoSingleton import GameTickDisplayInfoSingleton
# from org.allbinary.graphics.displayable.command.MyCommandsFactory import MyCommandsFactory
# from org.allbinary.graphics.displayable.event.DisplayChangeEvent import DisplayChangeEvent
# from org.allbinary.graphics.displayable.event.DisplayChangeEventHandler import DisplayChangeEventHandler
# from org.allbinary.graphics.font.MyFontProcessor import MyFontProcessor
# from org.allbinary.graphics.font.UpdateMyFontProcessor import UpdateMyFontProcessor
# from org.allbinary.graphics.form.CommandCurrentSelectionFormFactory import CommandCurrentSelectionFormFactory
# from org.allbinary.graphics.form.FormPaintable import FormPaintable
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
# from org.allbinary.graphics.paint.NullInitUpdatePaintable import NullInitUpdatePaintable
# from org.allbinary.graphics.paint.NullPaintable import NullPaintable
# from org.allbinary.graphics.paint.Paintable import Paintable
# from org.allbinary.graphics.paint.PaintableInterface import PaintableInterface
# from org.allbinary.image.opengles.OpenGLImageSpecificFactory import OpenGLImageSpecificFactory
# from org.allbinary.input.gyro.SensorGameUpdateProcessor import SensorGameUpdateProcessor
# from org.allbinary.input.gyro.SingleSensorGameUpdateProcessor import SingleSensorGameUpdateProcessor
# from org.allbinary.input.motion.button.BaseTouchInput import BaseTouchInput
# from org.allbinary.input.motion.button.NoButtonsTouchInputFactory import NoButtonsTouchInputFactory
# from org.allbinary.input.motion.button.TouchButtonFactory import TouchButtonFactory
# from org.allbinary.input.motion.button.TouchButtonsPaintableFactory import TouchButtonsPaintableFactory
# from org.allbinary.input.motion.button.TouchScreenFactory import TouchScreenFactory
# from org.allbinary.input.motion.gesture.observer.BasicMotionGesturesHandler import BasicMotionGesturesHandler
# from org.allbinary.logic.ABSystemWrapper import ABSystemWrapper
# from org.allbinary.logic.communication.log.ForcedLogUtil import ForcedLogUtil
# from org.allbinary.logic.communication.log.LogUtil import LogUtil
# from org.allbinary.logic.communication.log.PreLogUtil import PreLogUtil
# from org.allbinary.logic.string.StringMaker import StringMaker
# from org.allbinary.logic.string.StringUtil import StringUtil
# from org.allbinary.logic.system.os.OperatingSystemFactory import OperatingSystemFactory
# from org.allbinary.logic.system.security.licensing.AbeClientInformationInterface import AbeClientInformationInterface
# from org.allbinary.logic.util.event.AllBinaryEventObject import AllBinaryEventObject
# from org.allbinary.logic.util.event.EventStrings import EventStrings
# from org.allbinary.media.audio.AllBinaryMediaManager import AllBinaryMediaManager
# from org.allbinary.media.audio.PlayerQueue import PlayerQueue
# from org.allbinary.media.audio.PrimaryPlayerQueueFactory import PrimaryPlayerQueueFactory
# from org.allbinary.media.audio.SecondaryPlayerQueueFactory import SecondaryPlayerQueueFactory
# from org.allbinary.media.audio.SelectSound import SelectSound
# from org.allbinary.string.CommonSeps import CommonSeps
# from org.allbinary.string.CommonStrings import CommonStrings
# from org.allbinary.thread.SecondaryThreadPool import SecondaryThreadPool
# from org.allbinary.time.GameTickTimeDelayHelper import GameTickTimeDelayHelper
# from org.allbinary.time.GameTickTimeDelayHelperFactory import GameTickTimeDelayHelperFactory
# from org.allbinary.time.TimeDelayHelper import TimeDelayHelper
# from org.allbinary.util.ABHashtable import ABHashtable
# from org.allbinary.util.BasicArrayList import BasicArrayList
# from org.allbinary.util.BasicArrayListD import BasicArrayListD
# from org.allbinary.util.BasicArrayListUtil import BasicArrayListUtil
from ab.org.allbinary.game.displayable.canvas.GameCanvasRunnable import GameCanvasRunnable
from ab.org.allbinary.game.displayable.canvas.GameCanvasPauseRunnable import GameCanvasPauseRunnable
from ab.org.allbinary.game.displayable.canvas.FormUtil import FormUtil
from ab.org.allbinary.game.displayable.canvas.MyFormUtil import MyFormUtil
from ab.org.allbinary.game.displayable.canvas.EndGameInfo import EndGameInfo
from ab.org.allbinary.game.displayable.canvas.NoMenuInputProcessor import NoMenuInputProcessor
from ab.org.allbinary.game.displayable.canvas.NullDemoPaintable import NullDemoPaintable
from ab.org.allbinary.game.displayable.canvas.GameCanvasInputProcessor import GameCanvasInputProcessor
from ab.org.allbinary.game.displayable.canvas.FormInputProcessor import FormInputProcessor


