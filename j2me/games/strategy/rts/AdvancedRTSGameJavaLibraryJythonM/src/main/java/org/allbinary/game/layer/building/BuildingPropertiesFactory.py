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

from ab.java.lang.JavaRuntimeStatic import java_divide
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import lazy_static


class BuildingPropertiesFactory(object):
    instance = None

    def _init_fields(self):
        from ab.org.allbinary.graphics.paint.NullPaintable import NullPaintable
        self.damageFloatersPaintableInterface = NullPaintable.getInstance()

    def __init__(self):
        BuildingPropertiesFactory._init_fields(self)
    

    @staticmethod
    def getInstance():
        return BuildingPropertiesFactory.instance
    

    @java_hints(buildingLayer="BuildingLayer")
    def getEfficiencyPerLevel(self, buildingLayer):
        return java_divide(10000, buildingLayer.getMaxLevel()) + 10000 % buildingLayer.getMaxLevel()
    

    @java_hints(buildingLayer="BuildingLayer")
    def getDamageFloaters(self, buildingLayer):
        from ab.org.allbinary.game.combat.damage.DamageFloaters import DamageFloaters
        from ab.org.allbinary.game.combat.damage.PtsDamageFloaters import PtsDamageFloaters
        from ab.org.allbinary.game.configuration.feature.Features import Features
        from ab.org.allbinary.game.configuration.feature.GameFeatureFactory import GameFeatureFactory
        damageFloaters = DamageFloaters.getInstance()
        if Features.getInstance().isFeature(GameFeatureFactory.getInstance().DAMAGE_FLOATERS):
            damageFloaters = PtsDamageFloaters(buildingLayer)
            self.damageFloatersPaintableInterface = damageFloaters
        else:
            damageFloaters = DamageFloaters()
        return damageFloaters
    

    # throws Exception
    @java_hints(buildingLayer="BuildingLayer")
    def getHealthBar(self, buildingLayer):
        from ab.org.allbinary.game.configuration.feature.Features import Features
        from ab.org.allbinary.game.configuration.feature.GameFeatureFactory import GameFeatureFactory
        from ab.org.allbinary.game.graphics.hud.BasicHudFactory import BasicHudFactory
        from ab.org.allbinary.game.health.HealthBar import HealthBar
        from ab.org.allbinary.game.health.HealthBarTwodAnimation import HealthBarTwodAnimation
        from ab.org.allbinary.graphics.paint.NullPaintable import NullPaintable
        from ab.org.allbinary.graphics.paint.Paintable import Paintable
        from ab.org.allbinary.layer.AllBinaryLayer import AllBinaryLayer
        healthBar = NullPaintable.getInstance()
        if Features.getInstance().isFeature(GameFeatureFactory.getInstance().HEALTH_BARS):
            healthBar = HealthBar(buildingLayer, buildingLayer.getHealthInterface(), HealthBarTwodAnimation(buildingLayer, BasicHudFactory.getInstance().BOTTOMLEFT), -1)
        return healthBar
    

    def getHashtable(self):
        from ab.org.allbinary.logic.StdUtil import StdUtil
        from ab.org.allbinary.util.ABHashtable import ABHashtable
        return StdUtil.getInstance().createHashtable()
    

    @java_hints(buildingLayer="BuildingLayer")
    def getTrackingEvent(self, buildingLayer):
        from ab.org.allbinary.game.tracking.TrackingEvent import TrackingEvent
        return TrackingEvent(buildingLayer)
# from org.allbinary.game.combat.damage.DamageFloaters import DamageFloaters
# from org.allbinary.game.combat.damage.PtsDamageFloaters import PtsDamageFloaters
# from org.allbinary.game.configuration.feature.Features import Features
# from org.allbinary.game.configuration.feature.GameFeatureFactory import GameFeatureFactory
# from org.allbinary.game.graphics.hud.BasicHudFactory import BasicHudFactory
# from org.allbinary.game.health.HealthBar import HealthBar
# from org.allbinary.game.health.HealthBarTwodAnimation import HealthBarTwodAnimation
# from org.allbinary.game.tracking.TrackingEvent import TrackingEvent
# from org.allbinary.graphics.paint.NullPaintable import NullPaintable
# from org.allbinary.graphics.paint.Paintable import Paintable
# from org.allbinary.layer.AllBinaryLayer import AllBinaryLayer
# from org.allbinary.logic.StdUtil import StdUtil
# from org.allbinary.util.ABHashtable import ABHashtable


def _BuildingPropertiesFactory_instance():
    return BuildingPropertiesFactory()

lazy_static(BuildingPropertiesFactory, "instance", _BuildingPropertiesFactory_instance)

