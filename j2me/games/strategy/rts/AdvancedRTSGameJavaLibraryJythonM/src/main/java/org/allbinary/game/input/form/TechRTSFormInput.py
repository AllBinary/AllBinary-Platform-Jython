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
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_super_call
from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_predicate
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import java_substring, java_last_index_of, java_split, java_get_bytes, java_new_string, java_int_to_string
from ab.org.allbinary.game.input.form.RTSFormInput import RTSFormInput


@java_inherited_overloads
class TechRTSFormInput(RTSFormInput):
    def _java_defaults(self):
        vars(self).setdefault("EVENT", None)
        vars(self).setdefault("noMoneyGameNotificationEvent", None)

    def _init_fields(self):
        from ab.org.allbinary.logic.util.event.AllBinaryEventObject import AllBinaryEventObject
        self.EVENT = AllBinaryEventObject(self)
        if "noMoneyGameNotificationEvent" not in vars(self): self.noMoneyGameNotificationEvent = None
    

    @java_hints(groupInterface="list[Group]")
    def __init__(self, groupInterface):
        TechRTSFormInput._java_defaults(self)
        from ab.org.allbinary.game.layer.RTSGameStrings import RTSGameStrings
        from ab.org.allbinary.logic.java.bool.BooleanFactory import BooleanFactory
        from ab.org.allbinary.game.identification.Group import Group
        from ab.org.allbinary.game.layer.hud.event.GameNotificationEvent import GameNotificationEvent
        from ab.org.allbinary.graphics.color.BasicColorFactory import BasicColorFactory
        from ab.org.allbinary.logic.math.SmallIntegerSingletonFactory import SmallIntegerSingletonFactory
        super(TechRTSFormInput, self).__init__(groupInterface)
        TechRTSFormInput._init_fields(self)
        basicColorFactory = BasicColorFactory.getInstance()
        self.noMoneyGameNotificationEvent = GameNotificationEvent(self, RTSGameStrings.getInstance().NO_MONEY, SmallIntegerSingletonFactory.getInstance().getAt(2), basicColorFactory.WHITE, BooleanFactory.getInstance().FALSE)
    

    # throws Exception
    @java_hints(allBinaryGameLayerManager="AllBinaryGameLayerManager")
    def setAllBinaryGameLayerManager(self, allBinaryGameLayerManager):
        from ab.org.allbinary.game.layer.AllBinaryGameLayerManager import AllBinaryGameLayerManager
        from ab.org.allbinary.media.graphics.geography.map.BasicGeographicMap import BasicGeographicMap
        from ab.org.allbinary.media.graphics.geography.map.GeographicMapCompositeInterface import GeographicMapCompositeInterface
        java_super_call(super(TechRTSFormInput, self), "setAllBinaryGameLayerManager", allBinaryGameLayerManager)
        geographicMapCompositeInterface = allBinaryGameLayerManager
        geographicMapInterface = geographicMapCompositeInterface.getGeographicMapInterface()[0]
        self.noMoneyGameNotificationEvent.setBasicColorP(geographicMapInterface.getForegroundBasicColor())
    

    # throws Exception
    @java_hints(associatedRtsLayer="CollidableDestroyableDamageableLayer", rtsPlayerLayerInterface="RTSPlayerLayerInterface", layerManager="AllBinaryLayerManager", item="ABCustomItem", itemIndex="int")
    def processGameSpecific(self, associatedRtsLayer, rtsPlayerLayerInterface, layerManager, item, itemIndex):
        from ab.org.allbinary.game.layer.RTSInterface import RTSInterface
        from ab.org.allbinary.game.layer.RTSPlayerLayerInterface import RTSPlayerLayerInterface
        from ab.org.allbinary.game.layer.TechnologyRTSInterfaceImageItem import TechnologyRTSInterfaceImageItem
        from ab.org.allbinary.game.layer.capital.Capital import Capital
        from ab.org.allbinary.game.rts.technology.event.TechEventHandler import TechEventHandler
        from ab.org.allbinary.graphics.form.item.ABCustomItem import ABCustomItem
        from ab.org.allbinary.media.audio.BuildingSound import BuildingSound
        from ab.org.allbinary.string.CommonStrings import CommonStrings
        from ab.org.allbinary.game.layer.hud.event.GameNotificationEventHandler import GameNotificationEventHandler
        from ab.org.allbinary.game.layer.special.CollidableDestroyableDamageableLayer import CollidableDestroyableDamageableLayer
        from ab.org.allbinary.layer.AllBinaryLayerManager import AllBinaryLayerManager
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        from ab.org.allbinary.media.audio.ErrorSound import ErrorSound
        java_super_call(super(TechRTSFormInput, self), "process", layerManager)
        commonStrings = CommonStrings.getInstance()
        stringMaker = StringMaker()
        technologyRTSInterfaceImageItem = item
        rtsInterface = technologyRTSInterfaceImageItem.getRtsInterface()
        self.logUtil.putF(unicode(stringMaker.append("isUpgradeable: ").appendboolean(java_predicate(rtsInterface, "isUpgradeable"))), self, commonStrings.PROCESS)
        if java_predicate(rtsInterface, "isUpgradeable"):
            cost = rtsInterface.getUpgradeCost()
            capital = rtsPlayerLayerInterface.getCapital()
            stringMaker.delete(0, stringMaker.length())
            self.logUtil.putF(unicode(stringMaker.appendint(cost).append("<=").appendint(int(capital.getTotalMoney()))), self, commonStrings.PROCESS)
            if cost <= capital.getTotalMoney():
                rtsPlayerLayerInterface.add(BuildingSound.getInstance())
                capital.removeMoney(cost)
                rtsInterface.upgrade()
                technologyRTSInterfaceImageItem.update()
                TechEventHandler.getInstance().fireEvent(self.EVENT)
            else:
                rtsPlayerLayerInterface.add(ErrorSound.getInstance())
                if not (rtsPlayerLayerInterface.implmentsArtificialIntelligenceCompositeInterface()):
                    GameNotificationEventHandler.getInstance().fireEvent(self.noMoneyGameNotificationEvent)
# from org.allbinary.game.layer.RTSGameStrings import RTSGameStrings
# from org.allbinary.game.layer.RTSInterface import RTSInterface
# from org.allbinary.game.layer.RTSPlayerLayerInterface import RTSPlayerLayerInterface
# from org.allbinary.game.layer.TechnologyRTSInterfaceImageItem import TechnologyRTSInterfaceImageItem
# from org.allbinary.game.layer.capital.Capital import Capital
# from org.allbinary.game.rts.technology.event.TechEventHandler import TechEventHandler
# from org.allbinary.graphics.form.item.ABCustomItem import ABCustomItem
# from org.allbinary.media.audio.BuildingSound import BuildingSound
# from org.allbinary.string.CommonStrings import CommonStrings
# from org.allbinary.logic.java.bool.BooleanFactory import BooleanFactory
# from org.allbinary.game.identification.Group import Group
# from org.allbinary.game.layer.AllBinaryGameLayerManager import AllBinaryGameLayerManager
# from org.allbinary.game.layer.hud.event.GameNotificationEvent import GameNotificationEvent
# from org.allbinary.game.layer.hud.event.GameNotificationEventHandler import GameNotificationEventHandler
# from org.allbinary.game.layer.special.CollidableDestroyableDamageableLayer import CollidableDestroyableDamageableLayer
# from org.allbinary.graphics.color.BasicColorFactory import BasicColorFactory
# from org.allbinary.layer.AllBinaryLayerManager import AllBinaryLayerManager
# from org.allbinary.logic.util.event.AllBinaryEventObject import AllBinaryEventObject
# from org.allbinary.logic.math.SmallIntegerSingletonFactory import SmallIntegerSingletonFactory
# from org.allbinary.logic.string.StringMaker import StringMaker
# from org.allbinary.media.audio.ErrorSound import ErrorSound
# from org.allbinary.media.graphics.geography.map.BasicGeographicMap import BasicGeographicMap
# from org.allbinary.media.graphics.geography.map.GeographicMapCompositeInterface import GeographicMapCompositeInterface


