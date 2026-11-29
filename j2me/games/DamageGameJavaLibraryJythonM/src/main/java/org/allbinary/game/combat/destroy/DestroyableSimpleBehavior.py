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
# package org.allbinary.game.combat.destroy

from __future__ import absolute_import, division, print_function, unicode_literals

from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_predicate
from ab.org.allbinary.game.combat.destroy.DestroyableBaseBehavior import DestroyableBaseBehavior


@java_inherited_overloads
class DestroyableSimpleBehavior(DestroyableBaseBehavior):
    def _java_defaults(self):
        vars(self).setdefault("ownerLayer", None)
        vars(self).setdefault("destroyed", False)

    def _init_fields(self):
        if "ownerLayer" not in vars(self): self.ownerLayer = None
        self.destroyed = False
    

    def __init__(self, ownerLayer):
        DestroyableSimpleBehavior._java_defaults(self)
        from ab.org.allbinary.game.layer.CollidableCompositeLayer import CollidableCompositeLayer
        super(DestroyableSimpleBehavior, self).__init__()
        DestroyableSimpleBehavior._init_fields(self)
        self.ownerLayer = ownerLayer
    

    def isDestroyed(self):
        return self.destroyed
    

    def setDestroyed(self, destroyed):
        from ab.org.allbinary.game.combat.destroy.DestroyedLayerProcessor import DestroyedLayerProcessor
        self.destroyed = destroyed
        if java_predicate(self, "isDestroyed"):
            DestroyedLayerProcessor.getInstance().add(self.ownerLayer)
# from org.allbinary.game.layer.CollidableCompositeLayer import CollidableCompositeLayer


