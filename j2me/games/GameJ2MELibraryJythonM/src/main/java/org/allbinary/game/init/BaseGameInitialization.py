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
# package org.allbinary.game.init

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_predicate
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import lazy_static
from ab.org.allbinary.game.init.GameInitializationInterface import GameInitializationInterface


class BaseGameInitialization(GameInitializationInterface):
    NULL_BASE_GAME_INITIALIZATION = None

    def _init_fields(self):
        if "resourceInitializationArray" not in vars(self): self.resourceInitializationArray = None
        if "portion" not in vars(self): self.portion = 0
        if "initialized" not in vars(self): self.initialized = False
        self.EARLY_RESOURCES = 0
        self.GAME_RESOURCES = 1
        self.EARLY_CHANGABLE_RESOURCES = 2
        self.GAME_CHANGABLE_RESOURCES = 3
        if "gameInitialized" not in vars(self): self.gameInitialized = False
        if "allLoaded" not in vars(self): self.allLoaded = False
    

    @java_hints(resourceInitializationArray="list[ResourceInitialization]", portion="int")
    def __init__(self, resourceInitializationArray, portion):
        from ab.org.allbinary.game.resource.ResourceInitialization import ResourceInitialization
        BaseGameInitialization._init_fields(self)
        self.resourceInitializationArray = resourceInitializationArray
        self.portion = portion
    

    # throws Exception
    @java_hints(portion="int")
    def initKey(self, portion):
        pass
    

    # throws Exception
    @java_hints(abeClientInformation="AbeClientInformationInterface", portion="int")
    def initKeyMapping(self, abeClientInformation, portion):
        from ab.org.allbinary.game.configuration.event.ChangedGameFeatureListener import ChangedGameFeatureListener
        from ab.org.allbinary.game.configuration.feature.InputFeatureFactory import InputFeatureFactory
        from ab.org.allbinary.game.input.PlatformInputMappingFactory import PlatformInputMappingFactory
        from ab.org.allbinary.graphics.canvas.transition.progress.ProgressCanvasFactory import ProgressCanvasFactory
        from ab.org.allbinary.logic.system.security.licensing.AbeClientInformationInterface import AbeClientInformationInterface
        if ChangedGameFeatureListener.getInstance().isChangedFeature(InputFeatureFactory.getInstance().INPUT_MAPPING):
            PlatformInputMappingFactory.getInstance().getPersistentInputMappingInstance().init(abeClientInformation)
            ProgressCanvasFactory.getInstance().addNormalPortion(50, "Game Keys")
            ChangedGameFeatureListener.getInstance().remove(InputFeatureFactory.getInstance().INPUT_MAPPING)
    

    # throws Exception
    @java_hints(abeClientInformation="AbeClientInformationInterface", commandListener="CommandListener", level="int")
    def init(self, abeClientInformation, commandListener, level):
        from ab.javax.microedition.lcdui.CommandListener import CommandListener
        from ab.org.allbinary.game.input.PlatformInputMappingFactory import PlatformInputMappingFactory
        from ab.org.allbinary.game.input.event.GameKeyEventFactory import GameKeyEventFactory
        from ab.org.allbinary.game.resource.ResourceLoadingLevelFactory import ResourceLoadingLevelFactory
        from ab.org.allbinary.graphics.canvas.transition.progress.ProgressCanvas import ProgressCanvas
        from ab.org.allbinary.graphics.canvas.transition.progress.ProgressCanvasFactory import ProgressCanvasFactory
        from ab.org.allbinary.image.GameFeatureImageCacheFactory import GameFeatureImageCacheFactory
        from ab.org.allbinary.input.motion.CompleteMotionGestureInputToGameMotionGestureInput import CompleteMotionGestureInputToGameMotionGestureInput
        from ab.org.allbinary.input.motion.button.BasicTouchInputFactory import BasicTouchInputFactory
        from ab.org.allbinary.input.motion.button.CancelTouchButtonInputFactory import CancelTouchButtonInputFactory
        from ab.org.allbinary.logic.system.security.licensing.AbeClientInformationInterface import AbeClientInformationInterface
        resourceLoadingLevelFactory = ResourceLoadingLevelFactory.getInstance()
        if not (java_predicate(self, "isInitialized")) and (level == resourceLoadingLevelFactory.LOAD_ALL.getLevel() or level == resourceLoadingLevelFactory.LOAD_EARLY.getLevel()):
            localPortion = 40
            if level == resourceLoadingLevelFactory.LOAD_EARLY.getLevel():
                localPortion = 8
            self.setInitialized(True)
            self.initKey(self.getPortion())
            self.initKeyMapping(abeClientInformation, self.getPortion())
            GameKeyEventFactory.getInstance().init()
            progressCanvas = ProgressCanvasFactory.getInstance()
            progressCanvas.addNormalPortion(localPortion, "Game Key Events")
            BasicTouchInputFactory.getInstance().init(PlatformInputMappingFactory.getInstance().getPersistentInputMappingInstance().getInputMapping())
            CancelTouchButtonInputFactory.getInstance()
            progressCanvas.addNormalPortion(localPortion, "Touch Input")
            CompleteMotionGestureInputToGameMotionGestureInput.getInstance().init()
            progressCanvas.addNormalPortion(localPortion, "Motion Input")
            GameFeatureImageCacheFactory.init()
            progressCanvas.addNormalPortion(localPortion, "Image Cache")
            self.resourceInitializationArray[self.EARLY_RESOURCES].init()
    

    # throws Exception
    @java_hints(level="int")
    def resourceInitialization(self, level):
        from ab.org.allbinary.animation.FeaturedAnimationInterfaceFactoryInterfaceFactory import FeaturedAnimationInterfaceFactoryInterfaceFactory
        from ab.org.allbinary.game.resource.ResourceLoadingLevelFactory import ResourceLoadingLevelFactory
        resourceLoadingLevelFactory = ResourceLoadingLevelFactory.getInstance()
        if self.resourceAnimationChange() and level == resourceLoadingLevelFactory.LOAD_EARLY.getLevel():
            self.clearResources()
            self.resourceInitializationArray[self.EARLY_CHANGABLE_RESOURCES].init()
        if self.resourceAnimationChange() and level == resourceLoadingLevelFactory.LOAD_ALL.getLevel():
            if self.allLoaded:
                self.clearResources()
            if FeaturedAnimationInterfaceFactoryInterfaceFactory.getInstance().getList().size() == 0:
                self.resourceInitializationArray[self.EARLY_CHANGABLE_RESOURCES].init()
            self.resourceInitializationArray[self.GAME_CHANGABLE_RESOURCES].init()
            self.allLoaded = True
    

    def resourceAnimationChange(self):
        from ab.org.allbinary.game.configuration.GameConfigurationCentral import GameConfigurationCentral
        from ab.org.allbinary.game.configuration.event.ChangedGameFeatureListener import ChangedGameFeatureListener
        from ab.org.allbinary.game.configuration.feature.MainFeatureFactory import MainFeatureFactory
        changedGameFeatureListener = ChangedGameFeatureListener.getInstance()
        gameConfigurationCentral = GameConfigurationCentral.getInstance()
        if changedGameFeatureListener.isChangedGameConfiguration(gameConfigurationCentral.SCALE):
            return True
        if ChangedGameFeatureListener.getInstance().isChangedFeature(MainFeatureFactory.getInstance().STATIC):
            return True
        return False
    

    def clearResources(self):
        from ab.org.allbinary.animation.FeaturedAnimationInterfaceFactoryInterfaceFactory import FeaturedAnimationInterfaceFactoryInterfaceFactory
        from ab.org.allbinary.game.resource.FeaturedResourceRelativeRelationshipFactory import FeaturedResourceRelativeRelationshipFactory
        from ab.org.allbinary.image.GameFeatureImageCacheFactory import GameFeatureImageCacheFactory
        self.allLoaded = False
        GameFeatureImageCacheFactory.releaseAll()
        featuredAnimationInterfaceFactoryInterfaceFactory = FeaturedAnimationInterfaceFactoryInterfaceFactory.getInstance()
        featuredAnimationInterfaceFactoryInterfaceFactory.clear()
        FeaturedResourceRelativeRelationshipFactory.getInstance().clear()
    

    @java_hints(gameInitialized="bool")
    def setGameInitialized(self, gameInitialized):
        self.gameInitialized = gameInitialized
    

    def isGameInitialized(self):
        return self.gameInitialized
    

    def getPortion(self):
        return self.portion
    

    @java_hints(initialized="bool")
    def setInitialized(self, initialized):
        self.initialized = initialized
    

    def isInitialized(self):
        return self.initialized
# from javax.microedition.lcdui.CommandListener import CommandListener
# from org.allbinary.animation.FeaturedAnimationInterfaceFactoryInterfaceFactory import FeaturedAnimationInterfaceFactoryInterfaceFactory
# from org.allbinary.game.configuration.GameConfigurationCentral import GameConfigurationCentral
# from org.allbinary.game.configuration.event.ChangedGameFeatureListener import ChangedGameFeatureListener
# from org.allbinary.game.configuration.feature.InputFeatureFactory import InputFeatureFactory
# from org.allbinary.game.configuration.feature.MainFeatureFactory import MainFeatureFactory
# from org.allbinary.game.input.PlatformInputMappingFactory import PlatformInputMappingFactory
# from org.allbinary.game.input.event.GameKeyEventFactory import GameKeyEventFactory
# from org.allbinary.game.resource.FeaturedResourceRelativeRelationshipFactory import FeaturedResourceRelativeRelationshipFactory
# from org.allbinary.game.resource.ResourceInitialization import ResourceInitialization
# from org.allbinary.game.resource.ResourceLoadingLevelFactory import ResourceLoadingLevelFactory
# from org.allbinary.graphics.canvas.transition.progress.ProgressCanvas import ProgressCanvas
# from org.allbinary.graphics.canvas.transition.progress.ProgressCanvasFactory import ProgressCanvasFactory
# from org.allbinary.image.GameFeatureImageCacheFactory import GameFeatureImageCacheFactory
# from org.allbinary.input.motion.CompleteMotionGestureInputToGameMotionGestureInput import CompleteMotionGestureInputToGameMotionGestureInput
# from org.allbinary.input.motion.button.BasicTouchInputFactory import BasicTouchInputFactory
# from org.allbinary.input.motion.button.CancelTouchButtonInputFactory import CancelTouchButtonInputFactory
# from org.allbinary.logic.system.security.licensing.AbeClientInformationInterface import AbeClientInformationInterface


def _BaseGameInitialization_NULL_BASE_GAME_INITIALIZATION():
    from ab.org.allbinary.game.resource.ResourceInitialization import ResourceInitialization
    return BaseGameInitialization([None] * (0), 0)

lazy_static(BaseGameInitialization, "NULL_BASE_GAME_INITIALIZATION", _BaseGameInitialization_NULL_BASE_GAME_INITIALIZATION)

