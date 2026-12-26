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
# package org.allbinary.game.combat.canvas

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_super_call
from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.org.allbinary.game.displayable.canvas.AllBinaryGameCanvas import AllBinaryGameCanvas
from ab.org.allbinary.layer.BasicLayerProcessor import BasicLayerProcessor


@java_inherited_overloads
class CombatGameCanvas(AllBinaryGameCanvas):
    basicLayerProcessor = [None] * (0)
    

    @java_hints(cmdListener="CommandListener", gameLayerManager="AllBinaryGameLayerManager", highScoresFactoryInterface="HighScoresFactoryInterface", gameInitializationInterfaceFactoryInterface="BasicBuildGameInitializerFactory", buffered="bool")
    def __init__(self, cmdListener, gameLayerManager, highScoresFactoryInterface, gameInitializationInterfaceFactoryInterface, buffered):
        from ab.javax.microedition.lcdui.CommandListener import CommandListener
        from ab.org.allbinary.game.init.BasicBuildGameInitializerFactory import BasicBuildGameInitializerFactory
        from ab.org.allbinary.game.layer.AllBinaryGameLayerManager import AllBinaryGameLayerManager
        from ab.org.allbinary.game.score.HighScoresFactoryInterface import HighScoresFactoryInterface
        super(CombatGameCanvas, self).__init__(cmdListener, gameLayerManager, highScoresFactoryInterface, gameInitializationInterfaceFactoryInterface, buffered)
    

    def CombatGameCanvas_init(self):
        from ab.org.allbinary.game.combat.destroy.event.DestroyEventCircularStaticPool import DestroyEventCircularStaticPool
        from ab.org.allbinary.graphics.canvas.transition.progress.ProgressCanvasFactory import ProgressCanvasFactory
        DestroyEventCircularStaticPool.getInstance().init(self)
        ProgressCanvasFactory.getInstance().addNormalPortion(50, "Destroy Events")
    

    # throws Exception
    @java_hints(abeClientInformation="AbeClientInformationInterface")
    def initApp(self, abeClientInformation):
        from ab.org.allbinary.logic.system.security.licensing.AbeClientInformationInterface import AbeClientInformationInterface
        self.CombatGameCanvas_init()
        java_super_call(super(CombatGameCanvas, self), "initApp", abeClientInformation)
    

    @java_hints(portion="int")
    def initConfigurablePortion(self, portion):
        from ab.org.allbinary.game.combat.destroy.DestroyedLayerProcessor import DestroyedLayerProcessor
        from ab.org.allbinary.game.configuration.feature.Features import Features
        from ab.org.allbinary.game.configuration.feature.GameFeatureFactory import GameFeatureFactory
        from ab.org.allbinary.game.layer.drop.DropLayerProcessor import DropLayerProcessor
        from ab.org.allbinary.graphics.canvas.transition.progress.ProgressCanvasFactory import ProgressCanvasFactory
        DestroyedLayerProcessor.init()
        ProgressCanvasFactory.getInstance().addNormalPortion(portion, "Basic Processors")
        features = Features.getInstance()
        gameFeatureFactory = GameFeatureFactory.getInstance()
        if features.isFeature(gameFeatureFactory.DROPPED_ITEMS) and features.isFeature(gameFeatureFactory.DROPPED_ITEMS_FROM_DEATH):
            CombatGameCanvas.basicLayerProcessor = [None] * (2)
            CombatGameCanvas.basicLayerProcessor.__setitem__(0, DestroyedLayerProcessor.getInstance())
            CombatGameCanvas.basicLayerProcessor.__setitem__(1, DropLayerProcessor.getInstance())
        else:
            CombatGameCanvas.basicLayerProcessor = [None] * (1)
            CombatGameCanvas.basicLayerProcessor.__setitem__(0, DestroyedLayerProcessor.getInstance())
    

    # throws Exception
    def processPlayingGame(self):
        java_super_call(super(CombatGameCanvas, self), "processPlayingGame")
        index = len(CombatGameCanvas.basicLayerProcessor)
        while [index for index in (index - 1 if index > -1073741823 else (index - 1 if index != -2147483648 else 2147483647),)][0] >= 0:
            CombatGameCanvas.basicLayerProcessor[index].process(self.gameLayerManager)
    

    # throws Exception
    def cleanupGame(self):
        from ab.org.allbinary.game.combat.destroy.event.DestroyedEventHandler import DestroyedEventHandler
        from ab.org.allbinary.game.layer.identification.GroupLayerManagerListener import GroupLayerManagerListener
        java_super_call(super(CombatGameCanvas, self), "cleanupGame")
        index = len(CombatGameCanvas.basicLayerProcessor)
        while [index for index in (index - 1 if index > -1073741823 else (index - 1 if index != -2147483648 else 2147483647),)][0] >= 0:
            CombatGameCanvas.basicLayerProcessor[index].getList().clear()
        GroupLayerManagerListener.getInstance().clear()
        GroupLayerManagerListener.getInstance().log()
        DestroyedEventHandler.getInstance().removeAllListeners()
        self.cleanupManager()
    

    # throws Exception
    def cleanupManager(self):
        self.gameLayerManager.cleanup()
# from javax.microedition.lcdui.CommandListener import CommandListener
# from org.allbinary.game.combat.destroy.DestroyedLayerProcessor import DestroyedLayerProcessor
# from org.allbinary.game.combat.destroy.event.DestroyEventCircularStaticPool import DestroyEventCircularStaticPool
# from org.allbinary.game.combat.destroy.event.DestroyedEventHandler import DestroyedEventHandler
# from org.allbinary.game.configuration.feature.Features import Features
# from org.allbinary.game.configuration.feature.GameFeatureFactory import GameFeatureFactory
# from org.allbinary.game.init.BasicBuildGameInitializerFactory import BasicBuildGameInitializerFactory
# from org.allbinary.game.layer.AllBinaryGameLayerManager import AllBinaryGameLayerManager
# from org.allbinary.game.layer.drop.DropLayerProcessor import DropLayerProcessor
# from org.allbinary.game.layer.identification.GroupLayerManagerListener import GroupLayerManagerListener
# from org.allbinary.game.score.HighScoresFactoryInterface import HighScoresFactoryInterface
# from org.allbinary.graphics.canvas.transition.progress.ProgressCanvasFactory import ProgressCanvasFactory
# from org.allbinary.logic.system.security.licensing.AbeClientInformationInterface import AbeClientInformationInterface


