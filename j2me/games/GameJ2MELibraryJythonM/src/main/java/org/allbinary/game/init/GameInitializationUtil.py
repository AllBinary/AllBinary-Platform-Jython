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

from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import lazy_static


class GameInitializationUtil(object):
    instance = None

    def _init_fields(self):
        from ab.org.allbinary.game.configuration.event.GameInitializedEvent import GameInitializedEvent
        self.EVENT = GameInitializedEvent(self)

    def __init__(self):
        GameInitializationUtil._init_fields(self)
    

    # throws Exception
    @java_hints(abeClientInformation="AbeClientInformationInterface", canvas="MyCanvas", gameInitializationInterfaceFactoryInterface="BasicBuildGameInitializerFactory")
    def initDemo(self, abeClientInformation, canvas, gameInitializationInterfaceFactoryInterface):
        from ab.org.allbinary.game.configuration.event.ChangedGameFeatureListener import ChangedGameFeatureListener
        from ab.org.allbinary.game.configuration.event.GameInitializedEventHandler import GameInitializedEventHandler
        from ab.org.allbinary.game.configuration.feature.Features import Features
        from ab.org.allbinary.game.configuration.feature.MainFeatureFactory import MainFeatureFactory
        from ab.org.allbinary.game.resource.ResourceLoadingLevelFactory import ResourceLoadingLevelFactory
        from ab.org.allbinary.graphics.displayable.MyCanvas import MyCanvas
        from ab.org.allbinary.logic.system.security.licensing.AbeClientInformationInterface import AbeClientInformationInterface
        mainFeatureFactory = MainFeatureFactory.getInstance()
        if ChangedGameFeatureListener.getInstance().isChangedFeature(mainFeatureFactory.STATIC):
            gameInitializationInterface = gameInitializationInterfaceFactoryInterface.getInstance()
            features = Features.getInstance()
            if features.isFeature(mainFeatureFactory.LOAD_ALL):
                self.initGame(abeClientInformation, canvas, gameInitializationInterfaceFactoryInterface)
            elif features.isFeature(mainFeatureFactory.LOAD_ONDEMAND):
                resourceLoadingLevelFactory = ResourceLoadingLevelFactory.getInstance()
                gameInitializationInterface.init(abeClientInformation, canvas.getCustomCommandListener(), resourceLoadingLevelFactory.LOAD_EARLY.getLevel())
                self.EVENT.setResourceLoadingLevel(resourceLoadingLevelFactory.LOAD_EARLY)
            else:
                raise Exception("No Loading Feature Available")
            GameInitializedEventHandler.getInstance().fireEvent(self.EVENT)
    

    # throws Exception
    @java_hints(abeClientInformation="AbeClientInformationInterface", canvas="MyCanvas", gameInitializationInterfaceFactoryInterface="BasicBuildGameInitializerFactory")
    def initGame(self, abeClientInformation, canvas, gameInitializationInterfaceFactoryInterface):
        from ab.org.allbinary.game.configuration.event.ChangedGameFeatureListener import ChangedGameFeatureListener
        from ab.org.allbinary.game.configuration.event.GameInitializedEventHandler import GameInitializedEventHandler
        from ab.org.allbinary.game.configuration.feature.MainFeatureFactory import MainFeatureFactory
        from ab.org.allbinary.game.resource.ResourceLoadingLevelFactory import ResourceLoadingLevelFactory
        from ab.org.allbinary.graphics.displayable.MyCanvas import MyCanvas
        from ab.org.allbinary.logic.system.security.licensing.AbeClientInformationInterface import AbeClientInformationInterface
        if ChangedGameFeatureListener.getInstance().isChangedFeature(MainFeatureFactory.getInstance().STATIC):
            gameInitializationInterface = gameInitializationInterfaceFactoryInterface.getInstance()
            resourceLoadingLevelFactory = ResourceLoadingLevelFactory.getInstance()
            gameInitializationInterface.init(abeClientInformation, canvas.getCustomCommandListener(), resourceLoadingLevelFactory.LOAD_ALL.getLevel())
            self.EVENT.setResourceLoadingLevel(resourceLoadingLevelFactory.LOAD_ALL)
            GameInitializedEventHandler.getInstance().fireEvent(self.EVENT)
            ChangedGameFeatureListener.getInstance().remove(MainFeatureFactory.getInstance().STATIC)
    

    @staticmethod
    def getInstance():
        return GameInitializationUtil.instance
# from org.allbinary.game.configuration.event.ChangedGameFeatureListener import ChangedGameFeatureListener
# from org.allbinary.game.configuration.event.GameInitializedEvent import GameInitializedEvent
# from org.allbinary.game.configuration.event.GameInitializedEventHandler import GameInitializedEventHandler
# from org.allbinary.game.configuration.feature.Features import Features
# from org.allbinary.game.configuration.feature.MainFeatureFactory import MainFeatureFactory
# from org.allbinary.game.resource.ResourceLoadingLevelFactory import ResourceLoadingLevelFactory
# from org.allbinary.graphics.displayable.MyCanvas import MyCanvas
# from org.allbinary.logic.system.security.licensing.AbeClientInformationInterface import AbeClientInformationInterface


def _GameInitializationUtil_instance():
    return GameInitializationUtil()

lazy_static(GameInitializationUtil, "instance", _GameInitializationUtil_instance)

