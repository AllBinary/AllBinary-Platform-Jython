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
# package org.allbinary.game.multiplayer.layer

from __future__ import absolute_import, division, print_function, unicode_literals

from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_bases
from ab.org.allbinary.game.layer.special.CollidableDestroyableDamageableLayer import CollidableDestroyableDamageableLayer
from ab.org.allbinary.game.multiplayer.layer.MultiPlayerGameLayerInterface import MultiPlayerGameLayerInterface


@java_inherited_overloads
class MultiPlayerGameLayer(object):
    __metaclass__ = __import__("ab.java.lang.JavaRuntimeStatic", fromlist=["java_class_with_bases"]).java_class_with_bases(java_bases(CollidableDestroyableDamageableLayer, MultiPlayerGameLayerInterface))
    

    def __init__(self, remoteInfo, groupInterface, name, layerInfo, viewPosition):
        from ab.org.allbinary.game.identification.Group import Group
        from ab.org.allbinary.graphics.Rectangle import Rectangle
        from ab.org.allbinary.view.ViewPositionBase import ViewPositionBase
        super(MultiPlayerGameLayer, self).__init__(groupInterface, name, layerInfo, viewPosition)
    

    def getMultiplayerBehavior(self):
        from ab.org.allbinary.game.multiplayer.layer.MultiplayerBehavior import MultiplayerBehavior
        return MultiplayerBehavior.NULL_MULTIPLAYER_BEHAVIOR
    

    def setPingInfo(self, show):
        pass
    

    def setFiring(self, firing):
        pass
    

    def getFiring(self):
        return 0
# from org.allbinary.game.identification.Group import Group
# from org.allbinary.graphics.Rectangle import Rectangle
# from org.allbinary.view.ViewPositionBase import ViewPositionBase


