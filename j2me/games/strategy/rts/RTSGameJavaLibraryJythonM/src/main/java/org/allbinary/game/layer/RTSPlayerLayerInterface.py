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
# package org.allbinary.game.layer

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import java_bases
from ab.org.allbinary.game.ag.layer.hud.basic.notification.GameNotificationHudCompositeInterface import GameNotificationHudCompositeInterface
from ab.org.allbinary.game.input.BuildMenuCompositeInterface import BuildMenuCompositeInterface
from ab.org.allbinary.game.combat.destroy.event.DestroyedEventListenerInterface import DestroyedEventListenerInterface
from ab.org.allbinary.game.input.PlayerGameInputCompositeInterface import PlayerGameInputCompositeInterface
from ab.org.allbinary.game.tick.TickableInterface import TickableInterface
from ab.org.allbinary.game.layer.PathFindingLayerInterface import PathFindingLayerInterface


# Java interface
@java_inherited_overloads
class RTSPlayerLayerInterface(object):
    __metaclass__ = __import__("ab.java.lang.JavaRuntimeStatic", fromlist=["java_class_with_bases"]).java_class_with_bases(java_bases(GameNotificationHudCompositeInterface, BuildMenuCompositeInterface, PlayerGameInputCompositeInterface, DestroyedEventListenerInterface, TickableInterface, PathFindingLayerInterface))
    

    def getCapital(self):
        from ab.org.allbinary.game.layer.capital.Capital import Capital
        raise NotImplementedError()
    

    def getRTSFormInput(self):
        from ab.org.allbinary.game.input.form.RTSFormInput import RTSFormInput
        raise NotImplementedError()
    

    @java_hints(sound="Sound")
    def add(self, sound):
        from ab.org.allbinary.media.audio.Sound import Sound
        raise NotImplementedError()
    

    def getPlayerOwnedRTSLayers(self):
        raise NotImplementedError()
    

    def implmentsArtificialIntelligenceCompositeInterface(self):
        raise NotImplementedError()
# from org.allbinary.game.input.form.RTSFormInput import RTSFormInput
# from org.allbinary.game.layer.capital.Capital import Capital
# from org.allbinary.media.audio.Sound import Sound


