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
# package org.allbinary.media.image

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round


class ImageUnifierProperties(object):

    def _init_fields(self):
        if "rows" not in vars(self): self.rows = None
        if "columns" not in vars(self): self.columns = None
        if "imageUnifierCell" not in vars(self): self.imageUnifierCell = None
    

    def __init__(self):
        ImageUnifierProperties._init_fields(self)
    

    def getWidth(self):
        return (_jw if [_jw for _jw in (int(self.getColumns()) * int(self.getImageUnifierCell().getWidth()),)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000)
    

    def getHeight(self):
        return (_jw if [_jw for _jw in (int(self.getRows()) * int(self.getImageUnifierCell().getHeight()),)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000)
    

    def getRows(self):
        return self.rows
    

    @java_hints(rows="int")
    def setRows(self, rows):
        self.rows = rows
    

    def getColumns(self):
        return self.columns
    

    @java_hints(columns="int")
    def setColumns(self, columns):
        self.columns = columns
    

    def getImageUnifierCell(self):
        return self.imageUnifierCell
    

    @java_hints(imageUnifierCell="ImageUnifierCell")
    def setImageUnifierCell(self, imageUnifierCell):
        self.imageUnifierCell = imageUnifierCell


