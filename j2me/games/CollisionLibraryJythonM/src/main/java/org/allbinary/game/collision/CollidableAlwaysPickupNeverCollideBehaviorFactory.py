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
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import lazy_static
from ab.org.allbinary.game.collision.CollidableBaseBehaviorFactory import CollidableBaseBehaviorFactory


@java_inherited_overloads
class CollidableAlwaysPickupNeverCollideBehaviorFactory(CollidableBaseBehaviorFactory):
    instanceC = None
    def _java_defaults(self):
        vars(self).setdefault("instance", None)

    def _init_fields(self):
        self.instance = CollidableAlwaysPickupNeverCollideBehavior()

    def __init__(self):
        CollidableAlwaysPickupNeverCollideBehaviorFactory._java_defaults(self)
        super(CollidableAlwaysPickupNeverCollideBehaviorFactory, self).__init__()
        CollidableAlwaysPickupNeverCollideBehaviorFactory._init_fields(self)
    

    @staticmethod
    def getInstance():
        return CollidableAlwaysPickupNeverCollideBehaviorFactory.instanceC
    

    def createBehavior(self):
        return self.instance
from ab.org.allbinary.game.collision.CollidableAlwaysPickupNeverCollideBehavior import CollidableAlwaysPickupNeverCollideBehavior


def _CollidableAlwaysPickupNeverCollideBehaviorFactory_instanceC():
    return CollidableAlwaysPickupNeverCollideBehaviorFactory()

lazy_static(CollidableAlwaysPickupNeverCollideBehaviorFactory, "instanceC", _CollidableAlwaysPickupNeverCollideBehaviorFactory_instanceC)

