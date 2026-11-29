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
from ab.org.allbinary.graphics.form.ItemIndexDx import ItemIndexDx


@java_inherited_overloads
class ScrollSelectionFormHorizontalDx(ItemIndexDx):
    def _java_defaults(self):
        vars(self).setdefault("scrollSelectionForm", None)

    def _init_fields(self):
        if "scrollSelectionForm" not in vars(self): self.scrollSelectionForm = None
    

    def __init__(self, scrollSelectionForm):
        ScrollSelectionFormHorizontalDx._java_defaults(self)
        super(ScrollSelectionFormHorizontalDx, self).__init__()
        ScrollSelectionFormHorizontalDx._init_fields(self)
        self.scrollSelectionForm = scrollSelectionForm
    

    # throws Exception
    def getDx(self, index, item, dx, dy):
        from ab.org.allbinary.graphics.form.item.ABCustomItem import ABCustomItem
        return self.scrollSelectionForm.getSelectedIndexForPointHorizontalDx(index, item, dx, dy)
# from org.allbinary.graphics.form.item.ABCustomItem import ABCustomItem


