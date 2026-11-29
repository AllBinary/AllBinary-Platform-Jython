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
# package org.allbinary.graphics.form

from __future__ import absolute_import, division, print_function, unicode_literals

from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.org.allbinary.graphics.form.ItemPaintableFactory import ItemPaintableFactory


@java_inherited_overloads
class LockableFormPaintableFactory(ItemPaintableFactory):
    def _java_defaults(self):
        vars(self).setdefault("lockedIndex", 0)

    def _init_fields(self):
        if "lockedIndex" not in vars(self): self.lockedIndex = 0
    

    def __init__(self, lockedIndex):
        LockableFormPaintableFactory._java_defaults(self)
        super(LockableFormPaintableFactory, self).__init__()
        LockableFormPaintableFactory._init_fields(self)
        self.lockedIndex = lockedIndex
    

    # throws Exception
    def getInstanceItemPaintable(self, paintableForm):
        from ab.org.allbinary.graphics.form.LockablePaintable import LockablePaintable
        return LockablePaintable(self.lockedIndex)


