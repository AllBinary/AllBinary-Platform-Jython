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
# package org.allbinary.game.layer

from __future__ import absolute_import, division, print_function, unicode_literals

from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import lazy_static
from ab.java.lang.JavaRuntimeStatic import java_bases
from ab.org.allbinary.game.layer.NullPathFindingLayer import NullPathFindingLayer
from ab.org.allbinary.game.layer.RTSPlayerLayerInterface import RTSPlayerLayerInterface


@java_inherited_overloads
class NullRTSLayer(object):
    __metaclass__ = __import__("ab.java.lang.JavaRuntimeStatic", fromlist=["java_class_with_bases"]).java_class_with_bases(java_bases(NullPathFindingLayer, RTSPlayerLayerInterface))
    NULL_RTS_LAYER = None

    def __init__(self):
        super(NullRTSLayer, self).__init__()
    

    def getName(self):
        raise RuntimeError()
    

    # throws Exception
    def processInput(self, layerManager):
        from ab.org.allbinary.layer.AllBinaryLayerManager import AllBinaryLayerManager
        raise RuntimeError()
    

    def initInputProcessors(self):
        raise RuntimeError()
    

    def getGameNotificationHud(self):
        from ab.org.allbinary.game.ag.layer.hud.basic.notification.GameNotificationHud import GameNotificationHud
        raise RuntimeError()
    

    def getCurrentScrollSelectionForm(self):
        from ab.org.allbinary.graphics.form.ScrollSelectionForm import ScrollSelectionForm
        raise RuntimeError()
    

    def setCurrentScrollSelectionForm(self, currentScrollSelectionForm):
        from ab.org.allbinary.graphics.form.ScrollSelectionForm import ScrollSelectionForm
        raise RuntimeError()
    

    def getBuildingScrollSelectionForm(self):
        from ab.org.allbinary.graphics.form.ScrollSelectionForm import ScrollSelectionForm
        raise RuntimeError()
    

    def getPlayerGameInput(self):
        from ab.org.allbinary.game.input.PlayerGameInput import PlayerGameInput
        raise RuntimeError()
    

    def onEvent(self, eventObject):
        from ab.org.allbinary.logic.util.event.AllBinaryEventObject import AllBinaryEventObject
        raise RuntimeError()
    

    # throws Exception
    def onDestroyed(self, destroyedEvent):
        from ab.org.allbinary.game.combat.destroy.event.DestroyedEvent import DestroyedEvent
        raise RuntimeError()
    

    # throws Exception
    def processTick(self, allBinaryLayerManager):
        from ab.org.allbinary.layer.AllBinaryLayerManager import AllBinaryLayerManager
        raise RuntimeError()
    

    def getCapital(self):
        from ab.org.allbinary.game.layer.capital.Capital import Capital
        raise RuntimeError()
    

    def getRTSFormInput(self):
        from ab.org.allbinary.game.input.form.NullRTSFormInputFactory import NullRTSFormInputFactory
        from ab.org.allbinary.game.input.form.RTSFormInput import RTSFormInput
        return NullRTSFormInputFactory.getInstance()
    

    def add(self, sound):
        from ab.org.allbinary.media.audio.Sound import Sound
        raise RuntimeError()
    

    def getPlayerOwnedRTSLayers(self):
        raise RuntimeError()
    

    def implmentsArtificialIntelligenceCompositeInterface(self):
        raise RuntimeError()
# from org.allbinary.game.ag.layer.hud.basic.notification.GameNotificationHud import GameNotificationHud
# from org.allbinary.game.combat.destroy.event.DestroyedEvent import DestroyedEvent
# from org.allbinary.game.input.PlayerGameInput import PlayerGameInput
# from org.allbinary.game.input.form.NullRTSFormInputFactory import NullRTSFormInputFactory
# from org.allbinary.game.input.form.RTSFormInput import RTSFormInput
# from org.allbinary.game.layer.capital.Capital import Capital
# from org.allbinary.graphics.form.ScrollSelectionForm import ScrollSelectionForm
# from org.allbinary.layer.AllBinaryLayerManager import AllBinaryLayerManager
# from org.allbinary.logic.util.event.AllBinaryEventObject import AllBinaryEventObject
# from org.allbinary.media.audio.Sound import Sound


def _NullRTSLayer_NULL_RTS_LAYER():
    return NullRTSLayer()

lazy_static(NullRTSLayer, "NULL_RTS_LAYER", _NullRTSLayer_NULL_RTS_LAYER)

