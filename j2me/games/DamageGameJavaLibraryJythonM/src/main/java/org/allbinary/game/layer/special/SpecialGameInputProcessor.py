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
# package org.allbinary.game.layer.special

from __future__ import absolute_import, division, print_function, unicode_literals

from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.org.allbinary.game.input.GameInputProcessor import GameInputProcessor


@java_inherited_overloads
class SpecialGameInputProcessor(GameInputProcessor):
    def _java_defaults(self):
        vars(self).setdefault("collidableDestroyableDamageableLayer", None)

    def _init_fields(self):
        if "collidableDestroyableDamageableLayer" not in vars(self): self.collidableDestroyableDamageableLayer = None
    

    def __init__(self, collidableDestroyableDamageableLayer):
        SpecialGameInputProcessor._java_defaults(self)
        super(SpecialGameInputProcessor, self).__init__()
        SpecialGameInputProcessor._init_fields(self)
        self.collidableDestroyableDamageableLayer = collidableDestroyableDamageableLayer


