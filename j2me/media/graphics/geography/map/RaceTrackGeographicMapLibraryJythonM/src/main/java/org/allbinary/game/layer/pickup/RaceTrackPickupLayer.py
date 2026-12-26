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
# package org.allbinary.game.layer.pickup

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_super_call
from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_predicate
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.org.allbinary.game.layer.pickup.PickupLayer import PickupLayer


@java_inherited_overloads
class RaceTrackPickupLayer(PickupLayer):
    NAME = "RaceTrackPickupLayer"
    def _java_defaults(self):
        vars(self).setdefault("viewPositionEventHandler", None)

    def _init_fields(self):
        from ab.org.allbinary.view.event.ViewPositionEventHandler import ViewPositionEventHandler
        self.viewPositionEventHandler = ViewPositionEventHandler.getInstance()
    

    def __init__(self):
        RaceTrackPickupLayer._java_defaults(self)
        from ab.org.allbinary.game.layer.pickup.CountedPickedUpLayerInterfaceFactory import CountedPickedUpLayerInterfaceFactory
        from ab.org.allbinary.animation.NullAnimationFactory import NullAnimationFactory
        from ab.org.allbinary.game.multiplayer.layer.RemoteInfo import RemoteInfo
        from ab.org.allbinary.game.view.TileLayerPositionIntoViewPosition import TileLayerPositionIntoViewPosition
        from ab.org.allbinary.graphics.PointFactory import PointFactory
        from ab.org.allbinary.graphics.Rectangle import Rectangle
        super(RaceTrackPickupLayer, self).__init__(RaceTrackPickupLayer.NAME, RemoteInfo.REMOTE_INFO, 0, CountedPickedUpLayerInterfaceFactory.NULL_COUNTED_PICKUP_LAYER_FACTORY, NullAnimationFactory.getFactoryInstance().getInstance(0), Rectangle(PointFactory.getInstance().ZERO_ZERO, 0, 0), TileLayerPositionIntoViewPosition())
        RaceTrackPickupLayer._init_fields(self)
    

    @java_hints(tiledLayer="AllBinaryTiledLayer")
    def setTiledLayer(self, tiledLayer):
        from ab.org.allbinary.game.layer.AllBinaryTiledLayer import AllBinaryTiledLayer
        from ab.org.allbinary.game.view.TileLayerPositionIntoViewPosition import TileLayerPositionIntoViewPosition
        from ab.org.allbinary.layer.AllBinaryLayer import AllBinaryLayer
        viewPosition = self.getViewPosition()
        viewPosition.setTiledLayer(tiledLayer)
        self.viewPositionEventHandler.addListener(self)
    

    @java_hints(destroyed="bool")
    def setDestroyed(self, destroyed):
        java_super_call(super(RaceTrackPickupLayer, self), "setDestroyed", destroyed)
        if java_predicate(self, "isDestroyed"):
            self.viewPositionEventHandler.removeListener(self)
# from org.allbinary.animation.NullAnimationFactory import NullAnimationFactory
# from org.allbinary.game.identification.BasicGroupFactory import BasicGroupFactory
# from org.allbinary.game.layer.AllBinaryTiledLayer import AllBinaryTiledLayer
# from org.allbinary.game.multiplayer.layer.RemoteInfo import RemoteInfo
# from org.allbinary.game.view.TileLayerPositionIntoViewPosition import TileLayerPositionIntoViewPosition
# from org.allbinary.graphics.PointFactory import PointFactory
# from org.allbinary.graphics.Rectangle import Rectangle
# from org.allbinary.layer.AllBinaryLayer import AllBinaryLayer
# from org.allbinary.view.ViewPosition import ViewPosition
# from org.allbinary.view.event.ViewPositionEventHandler import ViewPositionEventHandler


