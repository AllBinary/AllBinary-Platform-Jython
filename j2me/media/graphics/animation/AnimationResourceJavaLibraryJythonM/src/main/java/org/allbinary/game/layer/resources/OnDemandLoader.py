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
# package org.allbinary.game.layer.resources

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_predicate
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import java_substring, java_last_index_of, java_split, java_get_bytes, java_new_string, java_int_to_string


class OnDemandLoader(object):

    def _init_fields(self):
        if "onDemandResourcesFactory" not in vars(self): self.onDemandResourcesFactory = None
        if "gameLayerPlacementInterfaceBasicArrayListFactoryInterfaceFactory" not in vars(self): self.gameLayerPlacementInterfaceBasicArrayListFactoryInterfaceFactory = None
        if "resourceAnimationInterfaceFactoryInterfaceFactory" not in vars(self): self.resourceAnimationInterfaceFactoryInterfaceFactory = None
    

    @java_hints(onDemandResourcesFactory="OnDemandResourcesFactory", gameLayerPlacementInterfaceBasicArrayListFactoryInterfaceFactory="GameLayerPlacementInterfaceBasicArrayListFactoryInterfaceFactory", resourceAnimationInterfaceFactoryInterfaceFactory="BaseResourceAnimationInterfaceFactoryInterfaceFactory")
    def __init__(self, onDemandResourcesFactory, gameLayerPlacementInterfaceBasicArrayListFactoryInterfaceFactory, resourceAnimationInterfaceFactoryInterfaceFactory):
        from ab.org.allbinary.animation.resource.BaseResourceAnimationInterfaceFactoryInterfaceFactory import BaseResourceAnimationInterfaceFactoryInterfaceFactory
        from ab.org.allbinary.game.layer.GameLayerPlacementInterfaceBasicArrayListFactoryInterfaceFactory import GameLayerPlacementInterfaceBasicArrayListFactoryInterfaceFactory
        OnDemandLoader._init_fields(self)
        self.onDemandResourcesFactory = onDemandResourcesFactory
        self.gameLayerPlacementInterfaceBasicArrayListFactoryInterfaceFactory = gameLayerPlacementInterfaceBasicArrayListFactoryInterfaceFactory
        self.resourceAnimationInterfaceFactoryInterfaceFactory = resourceAnimationInterfaceFactoryInterfaceFactory
    

    # throws Exception
    @java_hints(imageCache="ImageCache", level="int", loadingString="str")
    def init(self, imageCache, level, loadingString):
        from ab.org.allbinary.game.configuration.feature.Features import Features
        from ab.org.allbinary.game.configuration.feature.MainFeatureFactory import MainFeatureFactory
        from ab.org.allbinary.game.layer.LayerPlacementInterfaceBasicArrayListFactoryInterface import LayerPlacementInterfaceBasicArrayListFactoryInterface
        from ab.org.allbinary.game.resource.ResourceLoadingLevelFactory import ResourceLoadingLevelFactory
        from ab.org.allbinary.image.ImageCache import ImageCache
        resourceLoadingLevelFactory = ResourceLoadingLevelFactory.getInstance()
        if Features.getInstance().isFeature(MainFeatureFactory.getInstance().LOAD_ALL):
            if java_predicate(self.resourceAnimationInterfaceFactoryInterfaceFactory, "isInitialized"):
                return
            self.initAll(imageCache, loadingString)
        elif level != resourceLoadingLevelFactory.LOAD_ALL.getLevel():
            layerPlacementInterfaceBasicArrayListFactoryInterface = self.gameLayerPlacementInterfaceBasicArrayListFactoryInterfaceFactory.getInstance(level)
            self.initLevel(layerPlacementInterfaceBasicArrayListFactoryInterface, imageCache, level, loadingString)
    

    # throws Exception
    @java_hints(imageCache="ImageCache", loadingString="str")
    def initAll(self, imageCache, loadingString):
        from ab.org.allbinary.game.layer.resources.OnDemandResources import OnDemandResources
        from ab.org.allbinary.image.ImageCache import ImageCache
        index = 0
        portion = 120
        onDemandResources = None
        onDemandIndex = self.onDemandResourcesFactory.size()
        while [onDemandIndex for onDemandIndex in (onDemandIndex - 1 if onDemandIndex > -1073741823 else (onDemandIndex - 1 if onDemandIndex != -2147483648 else 2147483647),)][0] >= 0:
            onDemandResources = self.onDemandResourcesFactory.remove(onDemandIndex)
            if onDemandResources is not OnDemandResources.NULL_ON_DEMAND_RESOURCES:
                index = onDemandResources.initAt(imageCache, self.resourceAnimationInterfaceFactoryInterfaceFactory, portion, loadingString, index)
    

    # throws Exception
    @java_hints(layerPlacementInterfaceBasicArrayListFactoryInterface="LayerPlacementInterfaceBasicArrayListFactoryInterface", imageCache="ImageCache", level="int", loadingString="str")
    def initLevel(self, layerPlacementInterfaceBasicArrayListFactoryInterface, imageCache, level, loadingString):
        from ab.org.allbinary.game.layer.resources.OnDemandResources import OnDemandResources
        from ab.org.allbinary.game.layer.LayerPlacementInterfaceBasicArrayListFactoryInterface import LayerPlacementInterfaceBasicArrayListFactoryInterface
        from ab.org.allbinary.image.ImageCache import ImageCache
        from ab.org.allbinary.logic.communication.log.PreLogUtil import PreLogUtil
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        from ab.org.allbinary.string.CommonStrings import CommonStrings
        commonStrings = CommonStrings.getInstance()
        portion = 120
        index = 0
        onDemandArray = layerPlacementInterfaceBasicArrayListFactoryInterface.getOnDemandResources()
        PreLogUtil.put(unicode(StringMaker().append(commonStrings.START).appendint(len(onDemandArray))), self, "initLevel")
        onDemandResources = None
        onDemandIndex = len(onDemandArray)
        while [onDemandIndex for onDemandIndex in (onDemandIndex - 1 if onDemandIndex > -1073741823 else (onDemandIndex - 1 if onDemandIndex != -2147483648 else 2147483647),)][0] >= 0:
            onDemandResources = self.onDemandResourcesFactory.remove(onDemandArray[onDemandIndex])
            if onDemandResources is not OnDemandResources.NULL_ON_DEMAND_RESOURCES:
                index = onDemandResources.initAt(imageCache, self.resourceAnimationInterfaceFactoryInterfaceFactory, portion, loadingString, index)
# from org.allbinary.animation.resource.BaseResourceAnimationInterfaceFactoryInterfaceFactory import BaseResourceAnimationInterfaceFactoryInterfaceFactory
# from org.allbinary.game.configuration.feature.Features import Features
# from org.allbinary.game.configuration.feature.MainFeatureFactory import MainFeatureFactory
# from org.allbinary.game.layer.GameLayerPlacementInterfaceBasicArrayListFactoryInterfaceFactory import GameLayerPlacementInterfaceBasicArrayListFactoryInterfaceFactory
# from org.allbinary.game.layer.LayerPlacementInterfaceBasicArrayListFactoryInterface import LayerPlacementInterfaceBasicArrayListFactoryInterface
# from org.allbinary.game.resource.ResourceLoadingLevelFactory import ResourceLoadingLevelFactory
# from org.allbinary.image.ImageCache import ImageCache
# from org.allbinary.logic.communication.log.PreLogUtil import PreLogUtil
# from org.allbinary.logic.string.StringMaker import StringMaker
# from org.allbinary.string.CommonStrings import CommonStrings


