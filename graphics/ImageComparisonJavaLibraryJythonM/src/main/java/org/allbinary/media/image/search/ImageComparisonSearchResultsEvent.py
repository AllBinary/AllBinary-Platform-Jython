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
# package org.allbinary.media.image.search

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.org.allbinary.logic.util.event.AllBinaryEventObject import AllBinaryEventObject


@java_inherited_overloads
class ImageComparisonSearchResultsEvent(AllBinaryEventObject):
    def _java_defaults(self):
        vars(self).setdefault("imageComparisonSearch", None)

    def _init_fields(self):
        if "imageComparisonSearch" not in vars(self): self.imageComparisonSearch = None
    

    @java_hints(anyType="object", imageComparisonSearch="ImageComparisonSearch")
    def __init__(self, anyType, imageComparisonSearch):
        ImageComparisonSearchResultsEvent._java_defaults(self)
        super(ImageComparisonSearchResultsEvent, self).__init__(anyType)
        ImageComparisonSearchResultsEvent._init_fields(self)
        self.setImageComparisonSearch(imageComparisonSearch)
    

    def getImageComparisonSearch(self):
        return self.imageComparisonSearch
    

    @java_hints(imageComparisonSearch="ImageComparisonSearch")
    def setImageComparisonSearch(self, imageComparisonSearch):
        self.imageComparisonSearch = imageComparisonSearch


