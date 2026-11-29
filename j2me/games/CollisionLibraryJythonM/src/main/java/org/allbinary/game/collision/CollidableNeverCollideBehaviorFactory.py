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
from ab.java.lang.JavaRuntimeStatic import lazy_static
from ab.org.allbinary.game.collision.CollidableBaseBehaviorFactory import CollidableBaseBehaviorFactory


@java_inherited_overloads
class CollidableNeverCollideBehaviorFactory(CollidableBaseBehaviorFactory):
    instanceC = None
    def _java_defaults(self):
        vars(self).setdefault("instance", None)

    def _init_fields(self):
        self.instance = CollidableNeverCollideBehavior(False)

    def __init__(self):
        CollidableNeverCollideBehaviorFactory._java_defaults(self)
        super(CollidableNeverCollideBehaviorFactory, self).__init__()
        CollidableNeverCollideBehaviorFactory._init_fields(self)
    

    @staticmethod
    def getInstance():
        return CollidableNeverCollideBehaviorFactory.instanceC
    

    def createBehavior(self):
        return self.instance
from ab.org.allbinary.game.collision.CollidableNeverCollideBehavior import CollidableNeverCollideBehavior


def _CollidableNeverCollideBehaviorFactory_instanceC():
    return CollidableNeverCollideBehaviorFactory()

lazy_static(CollidableNeverCollideBehaviorFactory, "instanceC", _CollidableNeverCollideBehaviorFactory_instanceC)

