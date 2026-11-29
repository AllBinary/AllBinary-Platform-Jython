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
from ab.org.allbinary.graphics.form.ItemIndexPaintable import ItemIndexPaintable


@java_inherited_overloads
class MultipleScrollSelectionFormHorizontalPaintable(ItemIndexPaintable):
    def _java_defaults(self):
        vars(self).setdefault("multipleScrollSelectionForm", None)

    def _init_fields(self):
        if "multipleScrollSelectionForm" not in vars(self): self.multipleScrollSelectionForm = None
    

    def __init__(self, multipleScrollSelectionForm):
        MultipleScrollSelectionFormHorizontalPaintable._java_defaults(self)
        super(MultipleScrollSelectionFormHorizontalPaintable, self).__init__()
        MultipleScrollSelectionFormHorizontalPaintable._init_fields(self)
        self.multipleScrollSelectionForm = multipleScrollSelectionForm
    

    # throws Exception
    def paint(self, graphics, index, item, dx, dy):
        from ab.javax.microedition.lcdui.Graphics import Graphics
        from ab.org.allbinary.graphics.form.item.ABCustomItem import ABCustomItem
        return self.multipleScrollSelectionForm.paintHorizontal(graphics, index, item, dx, dy)
# from javax.microedition.lcdui.Graphics import Graphics
# from org.allbinary.graphics.form.item.ABCustomItem import ABCustomItem


