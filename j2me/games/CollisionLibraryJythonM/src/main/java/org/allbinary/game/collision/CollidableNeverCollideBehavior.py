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
from ab.org.allbinary.game.collision.CollidableBaseBehavior import CollidableBaseBehavior


@java_inherited_overloads
class CollidableNeverCollideBehavior(CollidableBaseBehavior):
    

    def __init__(self, isCollidable):
        super(CollidableNeverCollideBehavior, self).__init__(isCollidable)
    

    def isCollision(self, ownerLayer, allbinaryCollidableLayer):
        from ab.org.allbinary.game.layer.CollidableCompositeLayer import CollidableCompositeLayer
        return False
    

    # throws Exception
    def collide(self, ownerLayer, allbinaryCollidableLayer):
        from ab.org.allbinary.game.layer.CollidableCompositeLayer import CollidableCompositeLayer
        pass
    

    def collideInterface(self, ownerLayer, collidableInterfaceCompositeInterface):
        from ab.org.allbinary.game.layer.CollidableCompositeLayer import CollidableCompositeLayer
        pass
    

    def isCollisionInterface(self, ownerLayer, collidableInterfaceCompositeInterface):
        from ab.org.allbinary.game.layer.CollidableCompositeLayer import CollidableCompositeLayer
        return False
# from org.allbinary.game.layer.CollidableCompositeLayer import CollidableCompositeLayer


