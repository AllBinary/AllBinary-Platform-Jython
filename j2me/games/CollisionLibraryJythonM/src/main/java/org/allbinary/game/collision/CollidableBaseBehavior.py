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

from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import java_substring, java_last_index_of, java_split, java_get_bytes, java_new_string, java_int_to_string
from ab.org.allbinary.game.collision.CollidableInterface import CollidableInterface


class CollidableBaseBehavior(CollidableInterface):

    def _init_fields(self):
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        from ab.org.allbinary.string.CommonStrings import CommonStrings
        self.logUtil = LogUtil.getInstance()
        self.commonStrings = CommonStrings.getInstance()
        self.layerCollisionUtil = LayerCollisionUtil.getInstance()
        self.collidable = True
    

    @java_hints(collidable="bool")
    def __init__(self, collidable):
        CollidableBaseBehavior._init_fields(self)
        self.collidable = collidable
    

    def update(self):
        pass
    

    def getName(self):
        return __import__("ab.java.lang.JavaRuntimeStatic", fromlist=["java_class_name"]).java_class_name(type(self))
    

    @java_hints(collidable="bool")
    def setCollidable(self, collidable):
        self.collidable = collidable
    

    @java_hints(ownerLayer="CollidableCompositeLayer")
    def isCollidable(self, ownerLayer):
        from ab.org.allbinary.game.layer.CollidableCompositeLayer import CollidableCompositeLayer
        return self.collidable
    

    # throws Exception
    @java_hints(ownerLayer="CollidableCompositeLayer", allbinaryCollidableLayer="CollidableCompositeLayer")
    def collide(self, ownerLayer, allbinaryCollidableLayer):
        from ab.org.allbinary.game.layer.CollidableCompositeLayer import CollidableCompositeLayer
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        from ab.org.allbinary.string.CommonLabels import CommonLabels
        raise Exception(unicode(StringMaker().append(self.commonStrings.NOT_IMPLEMENTED).append(CommonLabels.getInstance().COLON_SEP).append(__import__("ab.java.lang.JavaRuntimeStatic", fromlist=["java_class_name"]).java_class_name(type(self)))))
    

    @java_hints(ownerLayer="CollidableCompositeLayer", collisionLayer="CollidableCompositeLayer")
    def isCollision(self, ownerLayer, collisionLayer):
        from ab.org.allbinary.game.layer.CollidableCompositeLayer import CollidableCompositeLayer
        return self.layerCollisionUtil.isCollision(ownerLayer, collisionLayer)
    

    @java_hints(ownerLayer="CollidableCompositeLayer", collidableInterfaceCompositeInterface="CollidableInterfaceCompositeInterface")
    def isCollisionInterface(self, ownerLayer, collidableInterfaceCompositeInterface):
        from ab.org.allbinary.game.layer.CollidableCompositeLayer import CollidableCompositeLayer
        from ab.org.allbinary.layer.AllBinaryLayer import AllBinaryLayer
        return self.layerCollisionUtil.isCollision(ownerLayer, collidableInterfaceCompositeInterface)
    

    # throws Exception
    @java_hints(ownerLayer="CollidableCompositeLayer", collidableInterfaceCompositeInterface="CollidableInterfaceCompositeInterface")
    def collideInterface(self, ownerLayer, collidableInterfaceCompositeInterface):
        from ab.org.allbinary.game.layer.CollidableCompositeLayer import CollidableCompositeLayer
        raise Exception(self.commonStrings.NOT_IMPLEMENTED)
    

    @java_hints(ownerLayer="CollidableCompositeLayer", graphics="Graphics")
    def paint(self, ownerLayer, graphics):
        from ab.javax.microedition.lcdui.Graphics import Graphics
        from ab.org.allbinary.game.layer.CollidableCompositeLayer import CollidableCompositeLayer
        pass
    

    @java_hints(layerInterface="AllBinaryLayer")
    def getCollisionTypeWith(self, layerInterface):
        from ab.org.allbinary.game.collision.CollisionTypeFactory import CollisionTypeFactory
        from ab.org.allbinary.layer.AllBinaryLayer import AllBinaryLayer
        return CollisionTypeFactory.getInstance().NONE
# from javax.microedition.lcdui.Graphics import Graphics
# from org.allbinary.game.layer.CollidableCompositeLayer import CollidableCompositeLayer
# from org.allbinary.layer.AllBinaryLayer import AllBinaryLayer
# from org.allbinary.logic.communication.log.LogUtil import LogUtil
# from org.allbinary.logic.string.StringMaker import StringMaker
# from org.allbinary.string.CommonLabels import CommonLabels
# from org.allbinary.string.CommonStrings import CommonStrings
from ab.org.allbinary.game.collision.LayerCollisionUtil import LayerCollisionUtil


