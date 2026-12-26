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
# package org.allbinary.media.image.comparison

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.org.allbinary.logic.util.event.AllBinaryEventObject import AllBinaryEventObject


@java_inherited_overloads
class ImageComparisonResultsEvent(AllBinaryEventObject):
    def _java_defaults(self):
        vars(self).setdefault("imageComparisonResult", None)

    def _init_fields(self):
        if "imageComparisonResult" not in vars(self): self.imageComparisonResult = None
    

    @java_hints(anyType="object", imageComparisonInfo="ImageComparisonResult")
    def __init__(self, anyType, imageComparisonInfo):
        ImageComparisonResultsEvent._java_defaults(self)
        super(ImageComparisonResultsEvent, self).__init__(anyType)
        ImageComparisonResultsEvent._init_fields(self)
        self.setImageComparisonResult(imageComparisonInfo)
    

    def getImageComparisonResult(self):
        return self.imageComparisonResult
    

    @java_hints(imageComparisonResult="ImageComparisonResult")
    def setImageComparisonResult(self, imageComparisonResult):
        self.imageComparisonResult = imageComparisonResult


