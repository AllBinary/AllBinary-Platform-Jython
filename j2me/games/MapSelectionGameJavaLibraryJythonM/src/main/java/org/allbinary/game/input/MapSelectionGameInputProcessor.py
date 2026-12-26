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
# package org.allbinary.game.input

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_new_inner
from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_predicate
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import java_substring, java_last_index_of, java_split, java_get_bytes, java_new_string, java_int_to_string
from ab.java.lang.JavaRuntimeStatic import java_bases
from ab.org.allbinary.canvas.Processor import Processor
from ab.org.allbinary.thread.ABRunnable import ABRunnable
from ab.org.allbinary.game.input.GameInputProcessorInterface import GameInputProcessorInterface
from ab.org.allbinary.game.input.PlayerGameInputCompositeInterface import PlayerGameInputCompositeInterface


@java_inherited_overloads
class MapSelectionGameInputProcessor(object):
    __metaclass__ = __import__("ab.java.lang.JavaRuntimeStatic", fromlist=["java_class_with_bases"]).java_class_with_bases(java_bases(Processor, GameInputProcessorInterface, PlayerGameInputCompositeInterface))
    @java_inherited_overloads
    class MapSelectionRunnable(ABRunnable):
        def _java_defaults(self):
            vars(self).setdefault("inputProcessor", None)

        def _init_fields(self):
            if "inputProcessor" not in vars(self): self.inputProcessor = None
        

        @java_hints(inputProcessor="MapSelectionGameInputProcessor")
        def __init__(self, inputProcessor):
            MapSelectionGameInputProcessor.MapSelectionRunnable._java_defaults(self)
            super(MapSelectionGameInputProcessor.MapSelectionRunnable, self).__init__()
            MapSelectionGameInputProcessor.MapSelectionRunnable._init_fields(self)
            self.inputProcessor = inputProcessor
        

        def run(self):
            from ab.org.allbinary.game.input.event.GameKeyEventHandler import GameKeyEventHandler
            from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
            from ab.org.allbinary.string.CommonStrings import CommonStrings
            from ab.org.allbinary.media.audio.SecondaryPlayerQueueFactory import SecondaryPlayerQueueFactory
            from ab.org.allbinary.media.audio.SelectSound import SelectSound
            try:
                self.setRunning(True)
                SecondaryPlayerQueueFactory.getInstance().add(SelectSound.getInstance())
                track = self.inputProcessor.preGameSelectorPaintable.getPreGameSelectionForm().getSelectedIndex() + 1
                wave = self.inputProcessor.raceTrackGeographicMapInterfaceFactoryInterface.getFirstWaveWithTrack(track)
                self.inputProcessor.gameCanvas.getLayerManager().getGameInfo().setCurrentLevel(wave)
                self.inputProcessor.gameCanvas.buildGameInit(False)
                GameKeyEventHandler.getInstance().removeListener(self.inputProcessor.getPlayerGameInput())
                self.setRunning(False)
            except Exception as e:
                self.setRunning(False)
                logUtil = LogUtil.getInstance()
                commonStrings = CommonStrings.getInstance()
                logUtil.put(commonStrings.EXCEPTION, self, commonStrings.RUN, e)
    def _java_defaults(self):
        vars(self).setdefault("logUtil", None)
        vars(self).setdefault("gameCanvas", None)
        vars(self).setdefault("raceTrackGeographicMapInterfaceFactoryInterface", None)
        vars(self).setdefault("preGameSelectorPaintable", None)
        vars(self).setdefault("inputTimeHelper", None)
        vars(self).setdefault("playerGameInput", None)
        vars(self).setdefault("lockedIndex", 0)
        vars(self).setdefault("abRunnable", None)

    def _init_fields(self):
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        from ab.org.allbinary.time.TimeDelayHelper import TimeDelayHelper
        self.logUtil = LogUtil.getInstance()
        if "gameCanvas" not in vars(self): self.gameCanvas = None
        if "raceTrackGeographicMapInterfaceFactoryInterface" not in vars(self): self.raceTrackGeographicMapInterfaceFactoryInterface = None
        if "preGameSelectorPaintable" not in vars(self): self.preGameSelectorPaintable = None
        self.inputTimeHelper = TimeDelayHelper(650)
        if "playerGameInput" not in vars(self): self.playerGameInput = None
        if "lockedIndex" not in vars(self): self.lockedIndex = 0
        self.abRunnable = java_new_inner(self, MapSelectionGameInputProcessor.MapSelectionRunnable, self)
    

    @java_hints(gameCanvas="AllBinaryGameCanvas", raceTrackGeographicMapInterfaceFactoryInterface="MultiLevelRaceTrackGeographicMapInterfaceFactoryInterface", mapSelectorPaintable="PreGameSelectorPaintable", lockedIndex="int")
    def __init__(self, gameCanvas, raceTrackGeographicMapInterfaceFactoryInterface, mapSelectorPaintable, lockedIndex):
        MapSelectionGameInputProcessor._java_defaults(self)
        from ab.org.allbinary.game.input.GameInputProcessorComposite import GameInputProcessorComposite
        from ab.org.allbinary.game.displayable.canvas.AllBinaryGameCanvas import AllBinaryGameCanvas
        from ab.org.allbinary.game.displayable.canvas.PreGameSelectorPaintable import PreGameSelectorPaintable
        from ab.org.allbinary.media.graphics.geography.map.racetrack.MultiLevelRaceTrackGeographicMapInterfaceFactoryInterface import MultiLevelRaceTrackGeographicMapInterfaceFactoryInterface
        super(MapSelectionGameInputProcessor, self).__init__()
        MapSelectionGameInputProcessor._init_fields(self)
        self.gameCanvas = gameCanvas
        self.raceTrackGeographicMapInterfaceFactoryInterface = raceTrackGeographicMapInterfaceFactoryInterface
        self.preGameSelectorPaintable = mapSelectorPaintable
        self.playerGameInput = GameInputProcessorComposite("Map Selection", self)
        self.lockedIndex = lockedIndex
    

    # throws Exception
    def process(self):
        self.getPlayerGameInput().update()
    

    # throws Exception
    @java_hints(list_="BasicArrayList")
    def onInput(self, list_):
        from ab.javax.microedition.lcdui.Canvas import Canvas
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        from ab.org.allbinary.logic.system.security.licensing.LockedFeatureNotificationUtil import LockedFeatureNotificationUtil
        from ab.org.allbinary.logic.system.security.licensing.LockedUtil import LockedUtil
        from ab.org.allbinary.game.input.event.GameKeyEventUtil import GameKeyEventUtil
        from ab.org.allbinary.media.audio.SecondaryPlayerQueueFactory import SecondaryPlayerQueueFactory
        from ab.org.allbinary.media.audio.SelectSound import SelectSound
        from ab.org.allbinary.thread.ThreadObjectUtil import ThreadObjectUtil
        size = list_.size()
        for index in range(0, size):
            anyType = list_.get(index)
            key = GameKeyEventUtil.getKey(anyType)
            if key == Canvas.LEFT or key == Canvas.RIGHT or key == Canvas.UP or key == Canvas.DOWN:
                if java_predicate(self.inputTimeHelper, "isTimeTNT"):
                    SecondaryPlayerQueueFactory.getInstance().add(SelectSound.getInstance())
                    self.preGameSelectorPaintable.getPreGameSelectionForm().processInputKey(key)
                    break
            elif key == Canvas.KEY_NUM0:
                selectedIndex = self.preGameSelectorPaintable.getPreGameSelectionForm().getSelectedIndex()
                if selectedIndex < self.lockedIndex or not (java_predicate(LockedUtil.getInstance(), "isLocked")):
                    if not (java_predicate(self.abRunnable, "isRunning")):
                        self.abRunnable.setRunning(True)
                        ThreadObjectUtil.getInstance().processThread(self.abRunnable)
                    break
                else:
                    LockedFeatureNotificationUtil.getInstance().fire()
            list_.clear()
    

    # throws Exception
    @java_hints(layerManager="AllBinaryLayerManager")
    def processInput(self, layerManager):
        from ab.org.allbinary.layer.AllBinaryLayerManager import AllBinaryLayerManager
        pass
    

    def initInputProcessors(self):
        pass
    

    def getName(self):
        return unicode(self)
    

    def getPlayerGameInput(self):
        return self.playerGameInput
# from javax.microedition.lcdui.Canvas import Canvas
# from org.allbinary.util.BasicArrayList import BasicArrayList
# from org.allbinary.logic.system.security.licensing.LockedFeatureNotificationUtil import LockedFeatureNotificationUtil
# from org.allbinary.logic.system.security.licensing.LockedUtil import LockedUtil
# from org.allbinary.game.displayable.canvas.AllBinaryGameCanvas import AllBinaryGameCanvas
# from org.allbinary.game.displayable.canvas.PreGameSelectorPaintable import PreGameSelectorPaintable
# from org.allbinary.game.input.event.GameKeyEventHandler import GameKeyEventHandler
# from org.allbinary.game.input.event.GameKeyEventUtil import GameKeyEventUtil
# from org.allbinary.layer.AllBinaryLayerManager import AllBinaryLayerManager
# from org.allbinary.logic.communication.log.LogUtil import LogUtil
# from org.allbinary.string.CommonStrings import CommonStrings
# from org.allbinary.media.audio.SecondaryPlayerQueueFactory import SecondaryPlayerQueueFactory
# from org.allbinary.media.audio.SelectSound import SelectSound
# from org.allbinary.media.graphics.geography.map.racetrack.MultiLevelRaceTrackGeographicMapInterfaceFactoryInterface import MultiLevelRaceTrackGeographicMapInterfaceFactoryInterface
# from org.allbinary.thread.ThreadObjectUtil import ThreadObjectUtil
# from org.allbinary.time.TimeDelayHelper import TimeDelayHelper


