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
# package org.allbinary.game.input

from __future__ import absolute_import, division, print_function, unicode_literals

from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.org.allbinary.logic.util.visitor.Visitor import Visitor


@java_inherited_overloads
class SelectAdvancedRTSLayerVisitor(Visitor):
    def _java_defaults(self):
        vars(self).setdefault("selectedRTSLayersPlayerGameInput", None)

    def _init_fields(self):
        if "selectedRTSLayersPlayerGameInput" not in vars(self): self.selectedRTSLayersPlayerGameInput = None
    

    def __init__(self, selectedRTSLayersPlayerGameInput):
        SelectAdvancedRTSLayerVisitor._java_defaults(self)
        super(SelectAdvancedRTSLayerVisitor, self).__init__()
        SelectAdvancedRTSLayerVisitor._init_fields(self)
        self.selectedRTSLayersPlayerGameInput = selectedRTSLayersPlayerGameInput
    

    def visit(self, anyType):
        from ab.org.allbinary.game.input.form.AssignWaypointsUtil import AssignWaypointsUtil
        from ab.org.allbinary.game.layer.AdvancedRTSGameLayer import AdvancedRTSGameLayer
        from ab.org.allbinary.game.layer.RTSLayer import RTSLayer
        from ab.org.allbinary.game.layer.building.BuildingLayer import BuildingLayer
        from ab.org.allbinary.game.layer.special.CollidableDestroyableDamageableLayer import CollidableDestroyableDamageableLayer
        from ab.org.allbinary.game.layer.unit.UnitLayer import UnitLayer
        from ab.org.allbinary.logic.NullUtil import NullUtil
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        selectedLayer = anyType
        if selectedLayer != CollidableDestroyableDamageableLayer.getNullInstance() and selectedLayer.getType() == BuildingLayer.getStaticType():
            rtsGameLayer = selectedLayer
            assignWaypointsUtil = AssignWaypointsUtil.getInstance()
            list_ = self.selectedRTSLayersPlayerGameInput.getSelectedBasicArrayList()
            currentRTSLayer = None
            unitLayer = None
            for index in range(list_.size() - 1, 0 - 1, -1):
                currentRTSLayer = list_.get(index)
                if currentRTSLayer.getType() == UnitLayer.getStaticType():
                    unitLayer = currentRTSLayer
                    unitLayer.setParentLayer(rtsGameLayer)
                    assignWaypointsUtil.set(unitLayer, rtsGameLayer)
        return NullUtil.getInstance().NULL_OBJECT
# from org.allbinary.game.input.form.AssignWaypointsUtil import AssignWaypointsUtil
# from org.allbinary.game.layer.AdvancedRTSGameLayer import AdvancedRTSGameLayer
# from org.allbinary.game.layer.RTSLayer import RTSLayer
# from org.allbinary.game.layer.building.BuildingLayer import BuildingLayer
# from org.allbinary.game.layer.special.CollidableDestroyableDamageableLayer import CollidableDestroyableDamageableLayer
# from org.allbinary.game.layer.unit.UnitLayer import UnitLayer
# from org.allbinary.logic.NullUtil import NullUtil
# from org.allbinary.util.BasicArrayList import BasicArrayList


