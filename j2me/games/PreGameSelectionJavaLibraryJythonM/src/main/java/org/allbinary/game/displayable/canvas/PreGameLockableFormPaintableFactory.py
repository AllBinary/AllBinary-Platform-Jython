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
# package org.allbinary.game.displayable.canvas

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.org.allbinary.graphics.form.ItemPaintableFactory import ItemPaintableFactory


@java_inherited_overloads
class PreGameLockableFormPaintableFactory(ItemPaintableFactory):
    def _java_defaults(self):
        vars(self).setdefault("lockedIndex", 0)

    def _init_fields(self):
        if "lockedIndex" not in vars(self): self.lockedIndex = 0
    

    @java_hints(lockedIndex="int")
    def __init__(self, lockedIndex):
        PreGameLockableFormPaintableFactory._java_defaults(self)
        super(PreGameLockableFormPaintableFactory, self).__init__()
        PreGameLockableFormPaintableFactory._init_fields(self)
        self.lockedIndex = lockedIndex
    

    # throws Exception
    @java_hints(paintableForm="PaintableForm")
    def getInstanceItemPaintable(self, paintableForm):
        from ab.org.allbinary.game.displayable.canvas.PreGameLockablePaintable import PreGameLockablePaintable
        from ab.org.allbinary.graphics.form.ItemPaintable import ItemPaintable
        from ab.org.allbinary.graphics.form.PaintableForm import PaintableForm
        from ab.org.allbinary.graphics.form.ScrollCurrentSelectionForm import ScrollCurrentSelectionForm
        return PreGameLockablePaintable(paintableForm, self.lockedIndex)
# from org.allbinary.graphics.form.ItemPaintable import ItemPaintable
# from org.allbinary.graphics.form.PaintableForm import PaintableForm
# from org.allbinary.graphics.form.ScrollCurrentSelectionForm import ScrollCurrentSelectionForm


