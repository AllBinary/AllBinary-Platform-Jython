# -*- coding: utf-8 -*-
# 
# AllBinary Open License Version 1 
# Copyright (c) 2003 AllBinary 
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
# package org.allbinary.game.input.form

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import java_substring, java_last_index_of, java_split, java_get_bytes, java_new_string, java_int_to_string


class RTSFormInput(object):

    def _init_fields(self):
        from ab.org.allbinary.game.identification.GroupCommonFactory import GroupCommonFactory
        from ab.org.allbinary.graphics.form.item.ABCustomItem import ABCustomItem
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        from ab.org.allbinary.game.layer.special.CollidableDestroyableDamageableLayer import CollidableDestroyableDamageableLayer
        from ab.org.allbinary.logic.StdUtil import StdUtil
        from ab.org.allbinary.media.graphics.geography.map.SimpleGeographicMapCellPositionFactory import SimpleGeographicMapCellPositionFactory
        self.logUtil = LogUtil.getInstance()
        self.groupCommonFactory = GroupCommonFactory.getInstance()
        self.hashtable = StdUtil.getInstance().createHashtable()
        self.newUnconstructedRTSLayerInterfaceArray = [None] * (7)
        if "groupInterfaceArray" not in vars(self): self.groupInterfaceArray = None
        self.selectedGeographicCellPosition = SimpleGeographicMapCellPositionFactory.NULL_GEOGRAPHIC_MAP_CELL_POSITION
        if "stickyItemSelected" not in vars(self): self.stickyItemSelected = False
        if "selectedStickyItemIndex" not in vars(self): self.selectedStickyItemIndex = 0
        self.selectedStickyItem = ABCustomItem.getNullInstance()
    

    @java_hints(groupInterfaceArray="list[Group]")
    def __init__(self, groupInterfaceArray):
        from ab.org.allbinary.direction.DirectionFactory import DirectionFactory
        from ab.org.allbinary.game.identification.Group import Group
        from ab.org.allbinary.game.layer.special.CollidableDestroyableDamageableLayer import CollidableDestroyableDamageableLayer
        RTSFormInput._init_fields(self)
        size = len(self.newUnconstructedRTSLayerInterfaceArray)
        for index in range(0, size):
            self.newUnconstructedRTSLayerInterfaceArray.__setitem__(index, CollidableDestroyableDamageableLayer.getNullInstance())
        self.groupInterfaceArray = groupInterfaceArray
        self.hashtable.put(DirectionFactory.getInstance().NAME, DirectionFactory.getInstance().DOWN)
        if groupInterfaceArray is not None:
            self.hashtable.put(self.groupCommonFactory.ID, groupInterfaceArray)
    

    # throws Exception
    @java_hints(allBinaryGameLayerManager="AllBinaryGameLayerManager")
    def setAllBinaryGameLayerManager(self, allBinaryGameLayerManager):
        from ab.org.allbinary.game.layer.AllBinaryGameLayerManager import AllBinaryGameLayerManager
        pass
    

    # throws Exception
    @java_hints(associatedRtsLayer="CollidableDestroyableDamageableLayer", rtsPlayerLayerInterface="RTSPlayerLayerInterface", layerManager="AllBinaryLayerManager", point="GPoint")
    def processAtPoint(self, associatedRtsLayer, rtsPlayerLayerInterface, layerManager, point):
        from ab.org.allbinary.game.layer.RTSPlayerLayerInterface import RTSPlayerLayerInterface
        from ab.org.allbinary.graphics.form.item.ABCustomItem import ABCustomItem
        from ab.org.allbinary.game.layer.special.CollidableDestroyableDamageableLayer import CollidableDestroyableDamageableLayer
        from ab.org.allbinary.graphics.GPoint import GPoint
        from ab.org.allbinary.graphics.form.ScrollSelectionForm import ScrollSelectionForm
        from ab.org.allbinary.layer.AllBinaryLayerManager import AllBinaryLayerManager
        index = self.getIndexAt(rtsPlayerLayerInterface, point)
        if index < 0:
            return
        scrollSelectionForm = rtsPlayerLayerInterface.getCurrentScrollSelectionForm()
        item = scrollSelectionForm.get(index)
        if item is None:
            return
        self.processGameSpecific(associatedRtsLayer, rtsPlayerLayerInterface, layerManager, item, index)
    

    # throws Exception
    @java_hints(layerManager="AllBinaryLayerManager")
    def process(self, layerManager):
        from ab.org.allbinary.game.layer.AllBinaryGameLayerManager import AllBinaryGameLayerManager
        from ab.org.allbinary.layer.AllBinaryLayerManager import AllBinaryLayerManager
        self.setAllBinaryGameLayerManager(layerManager)
    

    # throws Exception
    @java_hints(associatedRtsLayer="CollidableDestroyableDamageableLayer", rtsPlayerLayerInterface="RTSPlayerLayerInterface", layerManager="AllBinaryLayerManager", item="ABCustomItem", index="int")
    def processGameSpecific(self, associatedRtsLayer, rtsPlayerLayerInterface, layerManager, item, index):
        from ab.org.allbinary.game.layer.RTSPlayerLayerInterface import RTSPlayerLayerInterface
        from ab.org.allbinary.graphics.form.item.ABCustomItem import ABCustomItem
        from ab.org.allbinary.game.layer.special.CollidableDestroyableDamageableLayer import CollidableDestroyableDamageableLayer
        from ab.org.allbinary.layer.AllBinaryLayerManager import AllBinaryLayerManager
        pass
    

    # throws Exception
    @java_hints(associatedRtsLayer="CollidableDestroyableDamageableLayer", rtsPlayerLayerInterface="RTSPlayerLayerInterface", layerManager="AllBinaryLayerManager", point="GPoint")
    def processSticky(self, associatedRtsLayer, rtsPlayerLayerInterface, layerManager, point):
        from ab.org.allbinary.game.layer.RTSPlayerLayerInterface import RTSPlayerLayerInterface
        from ab.org.allbinary.graphics.form.item.ABCustomItem import ABCustomItem
        from ab.org.allbinary.game.layer.special.CollidableDestroyableDamageableLayer import CollidableDestroyableDamageableLayer
        from ab.org.allbinary.graphics.GPoint import GPoint
        from ab.org.allbinary.graphics.form.ScrollSelectionForm import ScrollSelectionForm
        from ab.org.allbinary.layer.AllBinaryLayerManager import AllBinaryLayerManager
        index = self.getIndexAt(rtsPlayerLayerInterface, point)
        if index < 0:
            return False
        scrollSelectionForm = rtsPlayerLayerInterface.getCurrentScrollSelectionForm()
        item = scrollSelectionForm.get(index)
        if item is None:
            return False
        self.processStickyGameSpecific(associatedRtsLayer, rtsPlayerLayerInterface, layerManager, item, index)
        return True
    

    # throws Exception
    @java_hints(associatedRtsLayer="CollidableDestroyableDamageableLayer", rtsPlayerLayerInterface="RTSPlayerLayerInterface", layerManager="AllBinaryLayerManager", item="ABCustomItem", index="int")
    def processStickyGameSpecific(self, associatedRtsLayer, rtsPlayerLayerInterface, layerManager, item, index):
        from ab.org.allbinary.game.layer.RTSPlayerLayerInterface import RTSPlayerLayerInterface
        from ab.org.allbinary.graphics.form.item.ABCustomItem import ABCustomItem
        from ab.org.allbinary.game.layer.special.CollidableDestroyableDamageableLayer import CollidableDestroyableDamageableLayer
        from ab.org.allbinary.layer.AllBinaryLayerManager import AllBinaryLayerManager
        pass
    

    # throws Exception
    @java_hints(rtsPlayerLayerInterface="RTSPlayerLayerInterface", point="GPoint")
    def getItemAt(self, rtsPlayerLayerInterface, point):
        from ab.org.allbinary.game.layer.RTSPlayerLayerInterface import RTSPlayerLayerInterface
        from ab.org.allbinary.graphics.form.item.ABCustomItem import ABCustomItem
        from ab.org.allbinary.graphics.GPoint import GPoint
        from ab.org.allbinary.graphics.form.ScrollSelectionForm import ScrollSelectionForm
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        from ab.org.allbinary.logic.string.StringUtil import StringUtil
        self.logUtil.putF(unicode(StringMaker().append("Point: ").append(StringUtil.getInstance().toString(point))), self, "getItemAt")
        scrollSelectionForm = rtsPlayerLayerInterface.getCurrentScrollSelectionForm()
        return scrollSelectionForm.getSelectedItem(point)
    

    # throws Exception
    @java_hints(rtsPlayerLayerInterface="RTSPlayerLayerInterface", point="GPoint")
    def getIndexAt(self, rtsPlayerLayerInterface, point):
        from ab.org.allbinary.game.layer.RTSPlayerLayerInterface import RTSPlayerLayerInterface
        from ab.org.allbinary.graphics.GPoint import GPoint
        from ab.org.allbinary.graphics.form.ScrollSelectionForm import ScrollSelectionForm
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        from ab.org.allbinary.logic.string.StringUtil import StringUtil
        self.logUtil.putF(unicode(StringMaker().append("Point: ").append(StringUtil.getInstance().toString(point))), self, "getItemAt")
        scrollSelectionForm = rtsPlayerLayerInterface.getCurrentScrollSelectionForm()
        return scrollSelectionForm.getSelectedIndexForPoint(point)
    

    # throws Exception
    @java_hints(layerManager="AllBinaryLayerManager", aItem="ABCustomItem", geographicMapCellPosition="GeographicMapCellPosition")
    def getInstance(self, layerManager, aItem, geographicMapCellPosition):
        from ab.org.allbinary.game.layer.RTSLayer import RTSLayer
        from ab.org.allbinary.game.layer.item.LayerInterfaceFactoryImageItem import LayerInterfaceFactoryImageItem
        from ab.org.allbinary.graphics.form.item.ABCustomItem import ABCustomItem
        from ab.org.allbinary.game.layer.AllBinaryGameLayerManager import AllBinaryGameLayerManager
        from ab.org.allbinary.game.layer.special.CollidableDestroyableDamageableLayer import CollidableDestroyableDamageableLayer
        from ab.org.allbinary.graphics.GPoint import GPoint
        from ab.org.allbinary.layer.AllBinaryLayerManager import AllBinaryLayerManager
        from ab.org.allbinary.layer.LayerInterfaceFactoryInterface import LayerInterfaceFactoryInterface
        from ab.org.allbinary.media.graphics.geography.map.GeographicMapCellPosition import GeographicMapCellPosition
        item = aItem
        layerInterfaceFactoryInterface = item.getLayerInterfaceFactoryInterface()
        cellPoint = geographicMapCellPosition.getPoint()
        if layerInterfaceFactoryInterface is not None:
            self.hashtable.put(AllBinaryGameLayerManager.ID, layerManager)
            return layerInterfaceFactoryInterface.getNextInstance(self.getHashtable(), cellPoint.getX(), cellPoint.getY(), cellPoint.getZ())
        return CollidableDestroyableDamageableLayer.getNullInstance()
    

    def getSelectedGeographicCellPosition(self):
        from ab.org.allbinary.media.graphics.geography.map.GeographicMapCellPosition import GeographicMapCellPosition
        return self.selectedGeographicCellPosition
    

    @java_hints(selectedGeographicCellPosition="GeographicMapCellPosition")
    def setSelectedGeographicCellPosition(self, selectedGeographicCellPosition):
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        from ab.org.allbinary.media.graphics.geography.map.GeographicMapCellPosition import GeographicMapCellPosition
        self.logUtil.putF(unicode(StringMaker().append("Selected GeographicMapCellPosition: ").append(unicode(selectedGeographicCellPosition))), self, "setSelectedGeographicCellPosition")
        self.selectedGeographicCellPosition = selectedGeographicCellPosition
    

    def isStickyItemSelected(self):
        return self.stickyItemSelected
    

    @java_hints(stickyItemSelected="bool")
    def setStickyItemSelected(self, stickyItemSelected):
        self.stickyItemSelected = stickyItemSelected
    

    def getSelectedStickyItem(self):
        from ab.org.allbinary.graphics.form.item.ABCustomItem import ABCustomItem
        return self.selectedStickyItem
    

    @java_hints(selectedStickyItem="ABCustomItem")
    def setSelectedStickyItem(self, selectedStickyItem):
        from ab.org.allbinary.graphics.form.item.ABCustomItem import ABCustomItem
        self.selectedStickyItem = selectedStickyItem
    

    def getSelectedStickyItemIndex(self):
        return self.selectedStickyItemIndex
    

    @java_hints(selectedStickyItemIndex="int")
    def setSelectedStickyItemIndex(self, selectedStickyItemIndex):
        self.selectedStickyItemIndex = selectedStickyItemIndex
    

    def getHashtable(self):
        from ab.org.allbinary.util.ABHashtable import ABHashtable
        return self.hashtable
# from org.allbinary.game.identification.GroupCommonFactory import GroupCommonFactory
# from org.allbinary.game.layer.RTSLayer import RTSLayer
# from org.allbinary.game.layer.RTSPlayerLayerInterface import RTSPlayerLayerInterface
# from org.allbinary.game.layer.item.LayerInterfaceFactoryImageItem import LayerInterfaceFactoryImageItem
# from org.allbinary.graphics.form.item.ABCustomItem import ABCustomItem
# from org.allbinary.logic.communication.log.LogUtil import LogUtil
# from org.allbinary.direction.DirectionFactory import DirectionFactory
# from org.allbinary.game.identification.Group import Group
# from org.allbinary.game.layer.AllBinaryGameLayerManager import AllBinaryGameLayerManager
# from org.allbinary.game.layer.special.CollidableDestroyableDamageableLayer import CollidableDestroyableDamageableLayer
# from org.allbinary.graphics.GPoint import GPoint
# from org.allbinary.graphics.form.ScrollSelectionForm import ScrollSelectionForm
# from org.allbinary.layer.AllBinaryLayerManager import AllBinaryLayerManager
# from org.allbinary.layer.LayerInterfaceFactoryInterface import LayerInterfaceFactoryInterface
# from org.allbinary.logic.StdUtil import StdUtil
# from org.allbinary.logic.string.StringMaker import StringMaker
# from org.allbinary.logic.string.StringUtil import StringUtil
# from org.allbinary.media.graphics.geography.map.GeographicMapCellPosition import GeographicMapCellPosition
# from org.allbinary.media.graphics.geography.map.SimpleGeographicMapCellPositionFactory import SimpleGeographicMapCellPositionFactory
# from org.allbinary.util.ABHashtable import ABHashtable


