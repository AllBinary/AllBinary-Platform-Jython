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

from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.org.allbinary.game.collision.CollidableNeverCollideBehavior import CollidableNeverCollideBehavior


@java_inherited_overloads
class CollidableAlwaysPickupNeverCollideBehavior(CollidableNeverCollideBehavior):
    

    def __init__(self):
        super(CollidableAlwaysPickupNeverCollideBehavior, self).__init__(True)
    

    def getCollisionTypeWith(self, layerInterface):
        from ab.org.allbinary.game.collision.CollisionTypeFactory import CollisionTypeFactory
        from ab.org.allbinary.layer.AllBinaryLayer import AllBinaryLayer
        return CollisionTypeFactory.getInstance().PICKUP
# from org.allbinary.layer.AllBinaryLayer import AllBinaryLayer


