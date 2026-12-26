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
# package org.allbinary.input.automation.module.game

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_predicate
from ab.java.lang.JavaRuntimeStatic import java_divide
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import java_substring, java_last_index_of, java_split, java_get_bytes, java_new_string, java_int_to_string
from ab.org.allbinary.input.automation.module.game.MeteredGameObjectInterface import MeteredGameObjectInterface


class MeteredGameObject(MeteredGameObjectInterface):

    def _init_fields(self):
        if "ratios" not in vars(self): self.ratios = None
        self.good = False
        self.dropping = False
        if "minX" not in vars(self): self.minX = None
        if "maxX" not in vars(self): self.maxX = None
        if "y" not in vars(self): self.y = None
        if "size" not in vars(self): self.size = None
        self.RATIOS_LABEL = "Ratios: "
        self.IS_GOOD_LABEL = "isGood: "
        self.IS_DROPPPING_LABEL = "isDropping: "
    

    @java_hints(bufferedImage="list[BufferedImage]", minX="int", maxX="int", y="int")
    def __init__(self, bufferedImage, minX, maxX, y):
        from ab.org.allbinary.input.automation.module.game.GraphicsAnalysisUtil import GraphicsAnalysisUtil
        MeteredGameObject._init_fields(self)
        self.setRatios([None] * (len(bufferedImage)))
        self.setMinX(minX)
        self.setMaxX(maxX)
        self.setY(y)
        self.setSize((_jw if [_jw for _jw in (maxX - minX,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000))
        for index in range(0, len(bufferedImage)):
            nominator = GraphicsAnalysisUtil.getNominator(bufferedImage[index], self.getMinX(), self.getMaxX(), self.getY())
            self.getRatios().__setitem__(index, float(java_fdiv(nominator, float(self.getSize()))))
        if float(self.getRatios()[len(bufferedImage) - 1]) > 0.93:
            self.setGood(True)
        else:
            self.setGood(False)
        if float(self.getRatios()[len(bufferedImage) - 1]) < float(self.getRatios()[0]):
            self.setDropping(True)
        else:
            self.setDropping(False)
    

    def isGood(self):
        return self.good
    

    @java_hints(good="bool")
    def setGood(self, good):
        self.good = good
    

    def isDropping(self):
        return self.dropping
    

    @java_hints(dropping="bool")
    def setDropping(self, dropping):
        self.dropping = dropping
    

    def getRatios(self):
        return self.ratios
    

    def toString(self):
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        from ab.org.allbinary.string.CommonSeps import CommonSeps
        stringBuffer = StringMaker()
        commonSeps = CommonSeps.getInstance()
        stringBuffer.append(commonSeps.NEW_LINE)
        stringBuffer.append(self.RATIOS_LABEL)
        index = 0
        while index < len(self.getRatios()):
            stringBuffer.append(unicode(self.getRatios()[index]))
            if index < (_jw if [_jw for _jw in (len(self.getRatios()) - 1,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000):
                stringBuffer.append(commonSeps.COMMA_SEP)
            index += 1
        stringBuffer.append(commonSeps.NEW_LINE)
        stringBuffer.append(self.IS_GOOD_LABEL)
        stringBuffer.appendboolean(java_predicate(self, "isGood"))
        stringBuffer.append(commonSeps.NEW_LINE)
        stringBuffer.append(self.IS_DROPPPING_LABEL)
        stringBuffer.appendboolean(java_predicate(self, "isDropping"))
        return unicode(stringBuffer)

    def __str__(self):
        return self.toString()
    

    @java_hints(ratios="list[float]")
    def setRatios(self, ratios):
        self.ratios = ratios
    

    def getMinX(self):
        return self.minX
    

    @java_hints(minX="int")
    def setMinX(self, minX):
        self.minX = minX
    

    def getMaxX(self):
        return self.maxX
    

    @java_hints(maxX="int")
    def setMaxX(self, maxX):
        self.maxX = maxX
    

    def getY(self):
        return self.y
    

    @java_hints(y="int")
    def setY(self, y):
        self.y = y
    

    def getSize(self):
        return self.size
    

    @java_hints(size="int")
    def setSize(self, size):
        self.size = size
# from java.awt.image.BufferedImage import BufferedImage
# from org.allbinary.logic.string.StringMaker import StringMaker
# from org.allbinary.string.CommonSeps import CommonSeps


