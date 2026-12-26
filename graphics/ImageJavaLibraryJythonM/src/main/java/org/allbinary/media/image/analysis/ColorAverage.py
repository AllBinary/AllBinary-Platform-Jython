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
# package org.allbinary.media.image.analysis

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import java_substring, java_last_index_of, java_split, java_get_bytes, java_new_string, java_int_to_string


class ColorAverage(object):

    def _init_fields(self):
        if "avgRed" not in vars(self): self.avgRed = 0.0
        if "avgGreen" not in vars(self): self.avgGreen = 0.0
        if "avgBlue" not in vars(self): self.avgBlue = 0.0
    

    def __init__(self):
        ColorAverage._init_fields(self)
        self.setAvgRed(0.0)
        self.setAvgGreen(0.0)
        self.setAvgBlue(0.0)
    

    def toString(self):
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        from ab.org.allbinary.string.CommonSeps import CommonSeps
        stringBuffer = StringMaker()
        stringBuffer.append("getAvgRed(): ")
        stringBuffer.appendfloat(self.getAvgRed())
        stringBuffer.append(CommonSeps.getInstance().NEW_LINE)
        stringBuffer.append("getAvgRed(): ")
        stringBuffer.appendfloat(self.getAvgRed())
        stringBuffer.append(CommonSeps.getInstance().NEW_LINE)
        stringBuffer.append("getAvgGreen(): ")
        stringBuffer.appendfloat(self.getAvgGreen())
        stringBuffer.append(CommonSeps.getInstance().NEW_LINE)
        return unicode(stringBuffer)

    def __str__(self):
        return self.toString()
    

    def getAvgRed(self):
        return self.avgRed
    

    @java_hints(avgRed="float")
    def setAvgRed(self, avgRed):
        self.avgRed = avgRed
    

    def getAvgGreen(self):
        return self.avgGreen
    

    @java_hints(avgGreen="float")
    def setAvgGreen(self, avgGreen):
        self.avgGreen = avgGreen
    

    def getAvgBlue(self):
        return self.avgBlue
    

    @java_hints(avgBlue="float")
    def setAvgBlue(self, avgBlue):
        self.avgBlue = avgBlue
# from org.allbinary.logic.string.StringMaker import StringMaker
# from org.allbinary.string.CommonSeps import CommonSeps


