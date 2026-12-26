# -*- coding: utf-8 -*-
# 
# AllBinary Open License Version 1 
# Copyright (c) 2006 AllBinary 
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
# package org.allbinary.game.layer.unit

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import java_substring, java_last_index_of, java_split, java_get_bytes, java_new_string, java_int_to_string
from ab.java.lang.JavaRuntimeStatic import java_index_of, java_trim, java_new_string, java_string_call, java_parse_int
from ab.java.lang.JavaRuntimeStatic import lazy_static
from ab.org.allbinary.graphics.form.item.ItemArraySingletonFactoryInterface import ItemArraySingletonFactoryInterface


class UnitItemArrayFactory(ItemArraySingletonFactoryInterface):
    ITEMS = None

    def _init_fields(self):
        from ab.org.allbinary.string.CommonSeps import CommonSeps
        from ab.org.allbinary.graphics.color.BasicColorFactory import BasicColorFactory
        self.commonSeps = CommonSeps.getInstance()
        self.basicColor = BasicColorFactory.getInstance().WHITE
        if "resources" not in vars(self): self.resources = None
    

    @java_hints(resources="list[BasicGameResources]")
    def __init__(self, resources):
        from ab.org.allbinary.game.layer.resources.BasicGameResources import BasicGameResources
        UnitItemArrayFactory._init_fields(self)
        self.resources = resources
    

    # throws Exception
    @java_hints(flagResources="FlagGameResources", layerInterfaceFactoryInterface="LayerInterfaceFactoryInterface")
    def createFlagItem(self, flagResources, layerInterfaceFactoryInterface):
        from ab.org.allbinary.game.layer.waypoint.FlagGameResources import FlagGameResources
        from ab.org.allbinary.graphics.form.item.ABCustomItem import ABCustomItem
        from ab.org.allbinary.layer.LayerInterfaceFactoryInterface import LayerInterfaceFactoryInterface
        name = flagResources.NAME
        index = name.find(self.commonSeps.SPACE)
        if index >= 0:
            name = java_substring(name, index)
        return self.createNamedFlagItem(flagResources, name, layerInterfaceFactoryInterface)
    

    # throws Exception
    @java_hints(flagResources="FlagGameResources", name="str", layerInterfaceFactoryInterface="LayerInterfaceFactoryInterface")
    def createNamedFlagItem(self, flagResources, name, layerInterfaceFactoryInterface):
        from ab.javax.microedition.lcdui.Image import Image
        from ab.javax.microedition.lcdui.ImageItem import ImageItem
        from ab.org.allbinary.game.layer.RTSGameStrings import RTSGameStrings
        from ab.org.allbinary.game.layer.item.LayerInterfaceFactoryImageItem import LayerInterfaceFactoryImageItem
        from ab.org.allbinary.game.layer.item.RTSLayerTextAnimation import RTSLayerTextAnimation
        from ab.org.allbinary.game.layer.waypoint.FlagGameResources import FlagGameResources
        from ab.org.allbinary.graphics.form.item.ABCustomItem import ABCustomItem
        from ab.org.allbinary.image.GameFeatureImageCacheFactory import GameFeatureImageCacheFactory
        from ab.org.allbinary.animation.Animation import Animation
        from ab.org.allbinary.image.ImageCache import ImageCache
        from ab.org.allbinary.layer.LayerInterfaceFactoryInterface import LayerInterfaceFactoryInterface
        IMAGE_CACHE = GameFeatureImageCacheFactory.getInstance()
        image = IMAGE_CACHE.getWithKey(flagResources.RESOURCE_ICON)
        item = LayerInterfaceFactoryImageItem(name, image, ImageItem.LAYOUT_DEFAULT, flagResources.NAME, self.basicColor, [RTSLayerTextAnimation(RTSGameStrings.getInstance().DRAGGABLE, image)], layerInterfaceFactoryInterface)
        return item
    

    # throws Exception
    def getItems(self):
        from ab.org.allbinary.graphics.form.item.ABCustomItem import ABCustomItem
        return UnitItemArrayFactory.ITEMS
    

    def getResources(self):
        from ab.org.allbinary.game.layer.resources.BasicGameResources import BasicGameResources
        return self.resources
    

    @java_hints(basicGameResources="BasicGameResources")
    def indexOf(self, basicGameResources):
        from ab.org.allbinary.game.layer.resources.BasicGameResources import BasicGameResources
        for index in range((_jw if [_jw for _jw in (len(self.resources) - 1,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000), 0 - 1, -1):
            if self.resources[index] is basicGameResources:
                return index
        return -1
# from javax.microedition.lcdui.Image import Image
# from javax.microedition.lcdui.ImageItem import ImageItem
# from org.allbinary.game.layer.RTSGameStrings import RTSGameStrings
# from org.allbinary.game.layer.item.LayerInterfaceFactoryImageItem import LayerInterfaceFactoryImageItem
# from org.allbinary.game.layer.item.RTSLayerTextAnimation import RTSLayerTextAnimation
# from org.allbinary.game.layer.resources.BasicGameResources import BasicGameResources
# from org.allbinary.game.layer.waypoint.FlagGameResources import FlagGameResources
# from org.allbinary.graphics.form.item.ABCustomItem import ABCustomItem
# from org.allbinary.image.GameFeatureImageCacheFactory import GameFeatureImageCacheFactory
# from org.allbinary.string.CommonSeps import CommonSeps
# from org.allbinary.animation.Animation import Animation
# from org.allbinary.graphics.color.BasicColor import BasicColor
# from org.allbinary.graphics.color.BasicColorFactory import BasicColorFactory
# from org.allbinary.graphics.form.item.CustomItemUtil import CustomItemUtil
# from org.allbinary.image.ImageCache import ImageCache
# from org.allbinary.layer.LayerInterfaceFactoryInterface import LayerInterfaceFactoryInterface


def _UnitItemArrayFactory_ITEMS():
    from ab.org.allbinary.graphics.form.item.ABCustomItem import ABCustomItem
    from ab.org.allbinary.graphics.form.item.CustomItemUtil import CustomItemUtil
    return CustomItemUtil.getInstance().CUSTOM_ITEM_ARRAY

lazy_static(UnitItemArrayFactory, "ITEMS", _UnitItemArrayFactory_ITEMS)

