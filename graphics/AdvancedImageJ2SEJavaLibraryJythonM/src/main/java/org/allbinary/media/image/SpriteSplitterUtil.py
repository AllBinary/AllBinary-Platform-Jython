# -*- coding: utf-8 -*-
# 
# AllBinary Open License Version 1 
# Copyright (c) 2022 AllBinary 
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

from ab.java.lang.JavaRuntimeStatic import java_divide
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import java_substring, java_last_index_of, java_split, java_get_bytes, java_new_string, java_int_to_string
from ab.java.lang.JavaRuntimeStatic import java_index_of, java_trim, java_new_string, java_string_call, java_parse_int
from ab.java.lang.JavaRuntimeStatic import lazy_static


class SpriteSplitterUtil(object):
    instance = None

    def _init_fields(self):
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        from ab.org.allbinary.string.CommonSeps import CommonSeps
        from ab.org.allbinary.string.CommonStrings import CommonStrings
        self.logUtil = LogUtil.getInstance()
        self.commonSeps = CommonSeps.getInstance()
        self.commonStrings = CommonStrings.getInstance()
        self.ANIMATIONS_LABELS = ["Row Total:", "Column Total:", "Column Total:", "Row Total:", "Column Total:", "Row Total:"]
        self.DIRECTIONAL_ANIMATIONS = "Directional DLRU"
        self.HORIZONTAL_ANIMATIONS = "Horizontal Animations"
        self.HORIZONTAL_SPRITE = "Horizontal A=R=Y F=C=X"
        self.ROW_NAME = ["idle", "walk", "attack", "defeat"]
        self._ROW = "_row"

    def __init__(self):
        SpriteSplitterUtil._init_fields(self)
    

    @staticmethod
    def getInstance():
        return SpriteSplitterUtil.instance
    

    # throws Exception
    @java_hints(imageProcessorInput="ImageProcessorInput", totalFrames="int", totalAnimations="int", widthReduction="int", heightReduction="int", increaseWidth="int", increaseHeight="int", spriteType="str", visitor="ImageProcessedVisitor")
    def process(self, imageProcessorInput, totalFrames, totalAnimations, widthReduction, heightReduction, increaseWidth, increaseHeight, spriteType, visitor):
        from ab.org.allbinary.media.image.ImageUtil import ImageUtil
        from ab.org.allbinary.media.image.ImageUnifierProperties import ImageUnifierProperties
        from ab.org.allbinary.media.image.ImageUnifierCell import ImageUnifierCell
        from ab.org.allbinary.media.image.ImageUnifierUtil import ImageUnifierUtil
        from ab.org.allbinary.media.image.ImageUtil import ImageUtil
        from ab.org.allbinary.media.image.ImageUnifierProperties import ImageUnifierProperties
        from ab.org.allbinary.media.image.ImageUnifierCell import ImageUnifierCell
        from ab.org.allbinary.media.image.ImageUnifierUtil import ImageUnifierUtil
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        bufferedImage = None
        generatedBufferedImageArray = None
        bufferedImageArray = imageProcessorInput.getBufferedImageArray()
        for index in range(0, len(bufferedImageArray)):
            bufferedImage = bufferedImageArray[index]
            self.logUtil.putF(spriteType, self, self.commonStrings.RUN)
            if spriteType == self.HORIZONTAL_SPRITE:
                cellHeight = java_divide(bufferedImage.getHeight(), totalAnimations)
                cellWidth = java_divide(bufferedImage.getWidth(), totalFrames)
                columns = totalFrames
                rows = totalAnimations
                generatedBufferedImageArray = [[None] * (columns) for _ in range(rows)]
                self.logUtil.putF("Processing Individual Cells columns: " + unicode(columns) + " rows: " + unicode(rows), self, self.commonStrings.RUN)
                self.logUtil.putF("Processing Individual Cells cellHeight: " + unicode(cellHeight) + " cellWidth: " + unicode(cellWidth), self, self.commonStrings.RUN)
                imageUtil = ImageUtil.getInstance()
                nameEnding = None
                x = 0
                y = 0
                for index2 in range(0, rows):
                    y = (_jw if [_jw for _jw in (cellHeight * index2,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000)
                    for index3 in range(0, columns):
                        x = (_jw if [_jw for _jw in (cellWidth * index3,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000)
                        generatedBufferedImageArray[index2].__setitem__(index3, bufferedImage.getSubimage((_jw if [_jw for _jw in (x + widthReduction,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000), (_jw if [_jw for _jw in (y + heightReduction,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000), (_jw if [_jw for _jw in (cellWidth - (widthReduction * 2),)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000), (_jw if [_jw for _jw in (cellHeight - (heightReduction * 2),)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000)))
                        if increaseWidth != 0 or increaseHeight != 0:
                            generatedBufferedImageArray[index2].__setitem__(index3, imageUtil.createBufferedImageAllowTranslate(generatedBufferedImageArray[index2][index3], (_jw if [_jw for _jw in (cellWidth + increaseWidth,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000), (_jw if [_jw for _jw in (cellHeight + increaseHeight,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000), False, True))
                        nameEnding = unicode(StringMaker().appendint(index2).append(self.commonSeps.UNDERSCORE).appendint(index3))
                        visitor.visit(generatedBufferedImageArray[index2][index3], nameEnding, index)
                self.logUtil.putF("Processing Rows from Cells", self, self.commonStrings.RUN)
                imageUnifierProperties = ImageUnifierProperties()
                imageUnifierProperties.setRows((1))
                imageUnifierProperties.setColumns((columns))
                imageUnifierCell = ImageUnifierCell(((_jw if [_jw for _jw in (cellWidth - (2 * widthReduction),)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000)), ((_jw if [_jw for _jw in (cellHeight - (2 * heightReduction),)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000)))
                imageUnifierProperties.setImageUnifierCell(imageUnifierCell)
                for index2 in range(0, rows):
                    y = (_jw if [_jw for _jw in (cellHeight * index2,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000)
                    tempBufferedImageArray = [None] * (columns)
                    for index3 in range(0, columns):
                        tempBufferedImageArray[index3] = generatedBufferedImageArray[index2][index3]
                        nameEnding = unicode(StringMaker().appendint(index2).append(self.commonSeps.UNDERSCORE).appendint(1).append(self._ROW))
                    generatedBufferedImage = ImageUnifierUtil.getInstance().getImage(tempBufferedImageArray, imageUnifierProperties)
                    visitor.visit(generatedBufferedImage, nameEnding, index)
            elif spriteType == self.HORIZONTAL_ANIMATIONS:
                pass
            elif spriteType == self.DIRECTIONAL_ANIMATIONS:
                totalFrames2 = 4
                cellHeight = java_divide(bufferedImage.getHeight(), totalFrames2)
                cellWidth = java_divide(bufferedImage.getWidth(), totalAnimations)
                columns = totalAnimations
                rows = totalFrames2
                generatedBufferedImageArray = [[None] * (columns) for _ in range(rows)]
                self.logUtil.putF("Processing Individual Cells for each Direction", self, self.commonStrings.RUN)
                nameEnding = None
                x = 0
                y = 0
                for index2 in range(0, rows):
                    y = (_jw if [_jw for _jw in (cellHeight * index2,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000)
                    for index3 in range(0, columns):
                        x = (_jw if [_jw for _jw in (cellWidth * index3,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000)
                        generatedBufferedImageArray[index2].__setitem__(index3, bufferedImage.getSubimage((_jw if [_jw for _jw in (x + widthReduction,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000), (_jw if [_jw for _jw in (y + heightReduction,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000), (_jw if [_jw for _jw in (cellWidth - (widthReduction * 2),)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000), (_jw if [_jw for _jw in (cellHeight - (heightReduction * 2),)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000)))
                        if increaseWidth != 0 or increaseHeight != 0:
                            generatedBufferedImageArray[index2].__setitem__(index3, ImageUtil.getInstance().createBufferedImageAllowTranslate(generatedBufferedImageArray[index2][index3], (_jw if [_jw for _jw in (cellWidth + increaseWidth,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000), (_jw if [_jw for _jw in (cellHeight + increaseHeight,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000), False, True))
                        nameEnding = unicode(StringMaker().append(self.commonStrings.DIRECTION_NAME[index2]).append(self.commonSeps.UNDERSCORE).appendint(index3))
                        visitor.visit(generatedBufferedImageArray[index2][index3], nameEnding, index)
                imageUnifierProperties = ImageUnifierProperties()
                imageUnifierProperties.setRows((1))
                imageUnifierProperties.setColumns((columns))
                imageUnifierCell = ImageUnifierCell(((_jw if [_jw for _jw in (cellWidth - (2 * widthReduction),)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000)) + increaseWidth, ((_jw if [_jw for _jw in (cellHeight - (2 * heightReduction) + increaseHeight,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000)))
                imageUnifierProperties.setImageUnifierCell(imageUnifierCell)
                self.logUtil.putF("Processing Rows from Cells for each Direction", self, self.commonStrings.RUN)
                for index2 in range(0, rows):
                    y = (_jw if [_jw for _jw in (cellHeight * index2,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000)
                    tempBufferedImageArray = [None] * (columns)
                    for index3 in range(0, columns):
                        tempBufferedImageArray[index3] = generatedBufferedImageArray[index2][index3]
                        nameEnding = unicode(StringMaker().append(self.commonStrings.DIRECTION_NAME[index2]).append(self.commonSeps.UNDERSCORE).appendint(1).append(self._ROW))
                    generatedBufferedImage = ImageUnifierUtil.getInstance().getImage(tempBufferedImageArray, imageUnifierProperties)
                    visitor.visit(generatedBufferedImage, nameEnding, index)
# from java.awt.image.BufferedImage import BufferedImage
# from org.allbinary.logic.communication.log.LogUtil import LogUtil
# from org.allbinary.logic.string.StringMaker import StringMaker
# from org.allbinary.string.CommonSeps import CommonSeps
# from org.allbinary.string.CommonStrings import CommonStrings


def _SpriteSplitterUtil_instance():
    return SpriteSplitterUtil()

lazy_static(SpriteSplitterUtil, "instance", _SpriteSplitterUtil_instance)

