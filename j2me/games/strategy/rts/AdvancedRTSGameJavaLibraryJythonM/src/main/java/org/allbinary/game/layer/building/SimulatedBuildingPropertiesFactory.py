# -*- coding: utf-8 -*-
# 
# AllBinary Open License Version 1 
# Copyright (c) 2025 AllBinary 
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
# package org.allbinary.game.layer.building

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import lazy_static
from ab.org.allbinary.game.layer.building.BuildingPropertiesFactory import BuildingPropertiesFactory


@java_inherited_overloads
class SimulatedBuildingPropertiesFactory(BuildingPropertiesFactory):
    instanceC = None

    def __init__(self):
        super(SimulatedBuildingPropertiesFactory, self).__init__()
    

    @staticmethod
    def getInstance():
        return SimulatedBuildingPropertiesFactory.instanceC
    

    @java_hints(buildingLayer="BuildingLayer")
    def getEfficiencyPerLevel(self, buildingLayer):
        return 0
    

    @java_hints(buildingLayer="BuildingLayer")
    def getDamageFloaters(self, buildingLayer):
        from ab.org.allbinary.game.combat.damage.DamageFloaters import DamageFloaters
        damageFloaters = DamageFloaters.getInstance()
        self.damageFloatersPaintableInterface = damageFloaters
        return damageFloaters
    

    # throws Exception
    @java_hints(buildingLayer="BuildingLayer")
    def getHealthBar(self, buildingLayer):
        from ab.org.allbinary.graphics.paint.NullPaintable import NullPaintable
        from ab.org.allbinary.graphics.paint.Paintable import Paintable
        return NullPaintable.getInstance()
    

    def getHashtable(self):
        from ab.org.allbinary.logic.StdUtil import StdUtil
        from ab.org.allbinary.util.ABHashtable import ABHashtable
        return StdUtil.getInstance().NULL_TABLE
    

    @java_hints(buildingLayer="BuildingLayer")
    def getTrackingEvent(self, buildingLayer):
        from ab.org.allbinary.game.tracking.TrackingEvent import TrackingEvent
        from ab.org.allbinary.game.tracking.TrackingEventHandler import TrackingEventHandler
        return TrackingEvent(TrackingEventHandler.getInstance())
# from org.allbinary.game.combat.damage.DamageFloaters import DamageFloaters
# from org.allbinary.game.tracking.TrackingEvent import TrackingEvent
# from org.allbinary.game.tracking.TrackingEventHandler import TrackingEventHandler
# from org.allbinary.graphics.paint.NullPaintable import NullPaintable
# from org.allbinary.graphics.paint.Paintable import Paintable
# from org.allbinary.logic.StdUtil import StdUtil
# from org.allbinary.util.ABHashtable import ABHashtable


def _SimulatedBuildingPropertiesFactory_instanceC():
    return SimulatedBuildingPropertiesFactory()

lazy_static(SimulatedBuildingPropertiesFactory, "instanceC", _SimulatedBuildingPropertiesFactory_instanceC)

