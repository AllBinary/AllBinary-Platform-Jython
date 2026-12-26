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
# package org.allbinary.game.collision

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_predicate
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import lazy_static


class LayerCollisionUtil(object):
    instance = None

    def _init_fields(self):
        if "collisionProcessor" not in vars(self): self.collisionProcessor = None
    

    @staticmethod
    def getInstance():
        return LayerCollisionUtil.instance
    

    def __init__(self):
        from ab.org.allbinary.game.collision.Collision2DProcessor import Collision2DProcessor
        from ab.org.allbinary.game.collision.CollisionThreedProcessor import CollisionThreedProcessor
        from ab.org.allbinary.game.configuration.feature.Features import Features
        from ab.org.allbinary.game.configuration.feature.GameFeatureFactory import GameFeatureFactory
        from ab.org.allbinary.graphics.opengles.OpenGLFeatureUtil import OpenGLFeatureUtil
        LayerCollisionUtil._init_fields(self)
        features = Features.getInstance()
        gameFeatureFactory = GameFeatureFactory.getInstance()
        if java_predicate(OpenGLFeatureUtil.getInstance(), "isAnyThreed") and not (features.isFeature(gameFeatureFactory.COLLISIONS_FORCED_TWO_DIMENSIONAL)):
            self.collisionProcessor = CollisionThreedProcessor()
        else:
            self.collisionProcessor = Collision2DProcessor()
    

    @java_hints(myLayer="AllBinaryLayer", myLayer2="AllBinaryLayer")
    def isCollision(self, myLayer, myLayer2):
        from ab.org.allbinary.layer.AllBinaryLayer import AllBinaryLayer
        return self.collisionProcessor.isCollision(myLayer, myLayer2)
# from org.allbinary.game.configuration.feature.Features import Features
# from org.allbinary.game.configuration.feature.GameFeatureFactory import GameFeatureFactory
# from org.allbinary.graphics.opengles.OpenGLFeatureUtil import OpenGLFeatureUtil
# from org.allbinary.layer.AllBinaryLayer import AllBinaryLayer


def _LayerCollisionUtil_instance():
    return LayerCollisionUtil()

lazy_static(LayerCollisionUtil, "instance", _LayerCollisionUtil_instance)

