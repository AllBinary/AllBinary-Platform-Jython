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
# package org.allbinary.game.input.form

from __future__ import absolute_import, division, print_function, unicode_literals

from ab.java.lang.JavaRuntimeStatic import java_super_call
from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_predicate
from ab.org.allbinary.game.input.form.RTSFormInput import RTSFormInput


@java_inherited_overloads
class CompositeRTSFormInput(RTSFormInput):
    def _java_defaults(self):
        vars(self).setdefault("rtsFormInputArray", None)
        vars(self).setdefault("itemIndex", None)
        vars(self).setdefault("isPrimaryWaypointCreator", False)

    def _init_fields(self):
        if "rtsFormInputArray" not in vars(self): self.rtsFormInputArray = None
        if "itemIndex" not in vars(self): self.itemIndex = None
        if "isPrimaryWaypointCreator" not in vars(self): self.isPrimaryWaypointCreator = False
    

    def __init__(self, groupInterface, isPrimaryWaypointCreator, itemIndex):
        CompositeRTSFormInput._java_defaults(self)
        from ab.org.allbinary.game.input.form.WaypointRTSFormInput import WaypointRTSFormInput
        from ab.org.allbinary.game.input.form.UnitRTSFormInput import UnitRTSFormInput
        from ab.org.allbinary.game.identification.Group import Group
        super(CompositeRTSFormInput, self).__init__(groupInterface)
        CompositeRTSFormInput._init_fields(self)
        self.itemIndex = itemIndex
        self.isPrimaryWaypointCreator = isPrimaryWaypointCreator
        self.rtsFormInputArray = [None] * (2)
        self.rtsFormInputArray[0] = WaypointRTSFormInput(self.groupInterfaceArray, isPrimaryWaypointCreator)
        self.rtsFormInputArray[1] = UnitRTSFormInput(self.groupInterfaceArray)
    

    # throws Exception
    def setAllBinaryGameLayerManager(self, allBinaryGameLayerManager):
        from ab.org.allbinary.game.layer.AllBinaryGameLayerManager import AllBinaryGameLayerManager
        from ab.org.allbinary.media.graphics.geography.map.BasicGeographicMap import BasicGeographicMap
        from ab.org.allbinary.media.graphics.geography.map.GeographicMapCompositeInterface import GeographicMapCompositeInterface
        java_super_call(super(CompositeRTSFormInput, self), "setAllBinaryGameLayerManager", allBinaryGameLayerManager)
        geographicMapCompositeInterface = allBinaryGameLayerManager
        geographicMapInterface = geographicMapCompositeInterface.getGeographicMapInterface()[0]
        size = len(self.rtsFormInputArray)
        for index in range(0, size):
            self.rtsFormInputArray[index].setAllBinaryGameLayerManager(allBinaryGameLayerManager)
    

    # throws Exception
    def processAtPoint(self, associatedRtsLayer, rtsPlayerLayerInterface, layerManager, point):
        from ab.org.allbinary.game.layer.RTSPlayerLayerInterface import RTSPlayerLayerInterface
        from ab.org.allbinary.game.layer.special.CollidableDestroyableDamageableLayer import CollidableDestroyableDamageableLayer
        from ab.org.allbinary.graphics.GPoint import GPoint
        from ab.org.allbinary.graphics.form.ScrollSelectionForm import ScrollSelectionForm
        from ab.org.allbinary.layer.AllBinaryLayerManager import AllBinaryLayerManager
        scrollSelectionForm = rtsPlayerLayerInterface.getCurrentScrollSelectionForm()
        index = scrollSelectionForm.getSelectedIndexForPoint(point)
        if java_predicate(self, "isStickyItemSelected") and associatedRtsLayer == CollidableDestroyableDamageableLayer.getNullInstance():
            if self.getSelectedStickyItemIndex() <= self.itemIndex[0]:
                self.rtsFormInputArray[0].processAtPoint(associatedRtsLayer, rtsPlayerLayerInterface, layerManager, point)
        elif index > self.itemIndex[0]:
            self.rtsFormInputArray[1].processAtPoint(associatedRtsLayer, rtsPlayerLayerInterface, layerManager, point)
    

    # throws Exception
    def processGameSpecific(self, associatedRtsLayer, rtsPlayerLayerInterface, layerManager, item, index):
        from ab.org.allbinary.game.layer.RTSPlayerLayerInterface import RTSPlayerLayerInterface
        from ab.org.allbinary.graphics.form.item.ABCustomItem import ABCustomItem
        from ab.org.allbinary.string.CommonStrings import CommonStrings
        from ab.org.allbinary.game.layer.special.CollidableDestroyableDamageableLayer import CollidableDestroyableDamageableLayer
        from ab.org.allbinary.layer.AllBinaryLayerManager import AllBinaryLayerManager
        from ab.org.allbinary.string.CommonLabels import CommonLabels
        commonStrings = CommonStrings.getInstance()
        self.logUtil.putF(unicode(CommonLabels.getInstance().INDEX_LABEL + index) + " > " + unicode(self.itemIndex[0]), self, commonStrings.PROCESS)
        if java_predicate(self, "isStickyItemSelected") and associatedRtsLayer == CollidableDestroyableDamageableLayer.getNullInstance():
            if self.getSelectedStickyItemIndex() <= self.itemIndex[0]:
                self.rtsFormInputArray[0].processGameSpecific(associatedRtsLayer, rtsPlayerLayerInterface, layerManager, item, index)
        elif index > self.itemIndex[0]:
            self.rtsFormInputArray[1].processGameSpecific(associatedRtsLayer, rtsPlayerLayerInterface, layerManager, item, index)
    

    # throws Exception
    def processSticky(self, associatedRtsLayer, rtsPlayerLayerInterface, layerManager, point):
        from ab.org.allbinary.game.layer.RTSPlayerLayerInterface import RTSPlayerLayerInterface
        from ab.org.allbinary.game.layer.special.CollidableDestroyableDamageableLayer import CollidableDestroyableDamageableLayer
        from ab.org.allbinary.graphics.GPoint import GPoint
        from ab.org.allbinary.layer.AllBinaryLayerManager import AllBinaryLayerManager
        return self.rtsFormInputArray[0].processSticky(associatedRtsLayer, rtsPlayerLayerInterface, layerManager, point)
    

    # throws Exception
    def processStickyGameSpecific(self, associatedRtsLayer, rtsPlayerLayerInterface, layerManager, item, index):
        from ab.org.allbinary.game.layer.RTSPlayerLayerInterface import RTSPlayerLayerInterface
        from ab.org.allbinary.graphics.form.item.ABCustomItem import ABCustomItem
        from ab.org.allbinary.game.layer.special.CollidableDestroyableDamageableLayer import CollidableDestroyableDamageableLayer
        from ab.org.allbinary.layer.AllBinaryLayerManager import AllBinaryLayerManager
        self.rtsFormInputArray[0].processStickyGameSpecific(associatedRtsLayer, rtsPlayerLayerInterface, layerManager, item, index)
    

    def getSelectedStickyItemIndex(self):
        return self.rtsFormInputArray[0].getSelectedStickyItemIndex()
    

    def isStickyItemSelected(self):
        return java_predicate(self.rtsFormInputArray[0], "isStickyItemSelected")
    

    def setStickyItemSelected(self, stickyItemSelected):
        self.rtsFormInputArray[0].setStickyItemSelected(stickyItemSelected)
    

    def getSelectedStickyItem(self):
        from ab.org.allbinary.graphics.form.item.ABCustomItem import ABCustomItem
        return self.rtsFormInputArray[0].getSelectedStickyItem()
    

    def setSelectedStickyItem(self, selectedStickyItem):
        from ab.org.allbinary.graphics.form.item.ABCustomItem import ABCustomItem
        self.rtsFormInputArray[0].setSelectedStickyItem(selectedStickyItem)
# from org.allbinary.game.layer.RTSPlayerLayerInterface import RTSPlayerLayerInterface
# from org.allbinary.graphics.form.item.ABCustomItem import ABCustomItem
# from org.allbinary.string.CommonStrings import CommonStrings
# from org.allbinary.game.identification.Group import Group
# from org.allbinary.game.layer.AllBinaryGameLayerManager import AllBinaryGameLayerManager
# from org.allbinary.game.layer.special.CollidableDestroyableDamageableLayer import CollidableDestroyableDamageableLayer
# from org.allbinary.graphics.GPoint import GPoint
# from org.allbinary.graphics.form.ScrollSelectionForm import ScrollSelectionForm
# from org.allbinary.layer.AllBinaryLayerManager import AllBinaryLayerManager
# from org.allbinary.media.graphics.geography.map.BasicGeographicMap import BasicGeographicMap
# from org.allbinary.media.graphics.geography.map.GeographicMapCompositeInterface import GeographicMapCompositeInterface
# from org.allbinary.string.CommonLabels import CommonLabels


