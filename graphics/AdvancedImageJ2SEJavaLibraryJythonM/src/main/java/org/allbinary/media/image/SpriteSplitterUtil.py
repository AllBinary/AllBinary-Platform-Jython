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

from ab.java.lang.JavaRuntimeStatic import java_divide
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
                    y = cellHeight * index2
                    for index3 in range(0, columns):
                        x = cellWidth * index3
                        generatedBufferedImageArray[index2][index3] = bufferedImage.getSubimage(x + widthReduction, y + heightReduction, cellWidth - (widthReduction * 2), cellHeight - (heightReduction * 2))
                        if increaseWidth != 0 or increaseHeight != 0:
                            generatedBufferedImageArray[index2][index3] = imageUtil.createBufferedImageAllowTranslate(generatedBufferedImageArray[index2][index3], cellWidth + increaseWidth, cellHeight + increaseHeight, False, True)
                        nameEnding = unicode(StringMaker().appendint(index2).append(self.commonSeps.UNDERSCORE).appendint(index3))
                        visitor.visit(generatedBufferedImageArray[index2][index3], nameEnding, index)
                self.logUtil.putF("Processing Rows from Cells", self, self.commonStrings.RUN)
                imageUnifierProperties = ImageUnifierProperties()
                imageUnifierProperties.setRows(unicode(1))
                imageUnifierProperties.setColumns(unicode(columns))
                imageUnifierCell = ImageUnifierCell(unicode(cellWidth - (2 * widthReduction)), unicode(cellHeight - (2 * heightReduction)))
                imageUnifierProperties.setImageUnifierCell(imageUnifierCell)
                for index2 in range(0, rows):
                    y = cellHeight * index2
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
                    y = cellHeight * index2
                    for index3 in range(0, columns):
                        x = cellWidth * index3
                        generatedBufferedImageArray[index2][index3] = bufferedImage.getSubimage(x + widthReduction, y + heightReduction, cellWidth - (widthReduction * 2), cellHeight - (heightReduction * 2))
                        if increaseWidth != 0 or increaseHeight != 0:
                            generatedBufferedImageArray[index2][index3] = ImageUtil.getInstance().createBufferedImageAllowTranslate(generatedBufferedImageArray[index2][index3], cellWidth + increaseWidth, cellHeight + increaseHeight, False, True)
                        nameEnding = unicode(StringMaker().append(self.commonStrings.DIRECTION_NAME[index2]).append(self.commonSeps.UNDERSCORE).appendint(index3))
                        visitor.visit(generatedBufferedImageArray[index2][index3], nameEnding, index)
                imageUnifierProperties = ImageUnifierProperties()
                imageUnifierProperties.setRows(unicode(1))
                imageUnifierProperties.setColumns(unicode(columns))
                imageUnifierCell = ImageUnifierCell(unicode(cellWidth - (2 * widthReduction)) + increaseWidth, unicode(cellHeight - (2 * heightReduction) + increaseHeight))
                imageUnifierProperties.setImageUnifierCell(imageUnifierCell)
                self.logUtil.putF("Processing Rows from Cells for each Direction", self, self.commonStrings.RUN)
                for index2 in range(0, rows):
                    y = cellHeight * index2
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

