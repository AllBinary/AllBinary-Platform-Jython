# -*- coding: utf-8 -*-
# Generated Code Do Not Modify
# package org.allbinary.game.collision

from __future__ import absolute_import, division, print_function, unicode_literals

from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.org.allbinary.game.collision.CollisionProcessor import CollisionProcessor


@java_inherited_overloads
class CollisionThreedProcessor(CollisionProcessor):

    def __init__(self):
        super(CollisionThreedProcessor, self).__init__()
    

    def isCollision(self, myLayer, myLayer2):
        from ab.org.allbinary.layer.AllBinaryLayer import AllBinaryLayer
        if myLayer2.getXP() >= myLayer.getX2() or myLayer2.getYP() >= myLayer.getY2() or myLayer2.getX2() <= myLayer.getXP() or myLayer2.getY2() <= myLayer.getYP() or myLayer2.getZP() < myLayer.getZ2() or myLayer2.getZ2() > myLayer.getZP():
            return False
        else:
            return True
# from org.allbinary.layer.AllBinaryLayer import AllBinaryLayer


