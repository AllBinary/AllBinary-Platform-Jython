# -*- coding: utf-8 -*-
# Generated Code Do Not Modify
# package org.allbinary.media.image

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_divide
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import lazy_static


class BufferedImageUtil2(object):
    instance = None

    def _init_fields(self):
        self.imageUtil = ImageUtil.getInstance()

    def __init__(self):
        BufferedImageUtil2._init_fields(self)
    

    @staticmethod
    def getInstance():
        return BufferedImageUtil2.instance
    

    @java_hints(bufferedImageArray="list[BufferedImage]")
    def createSpriteImage(self, bufferedImageArray):
        columns = len(bufferedImageArray)
        max = columns
        rows = 0
        if len(bufferedImageArray) < columns:
            columns = len(bufferedImageArray)
        rows = (java_idiv(len(bufferedImageArray), columns))
        if java_irem(len(bufferedImageArray), columns) != 0:
            rows = rows + 1 if rows != 2147483647 else -2147483648
        bufferedImage = self.imageUtil.create(bufferedImageArray[0].getWidth(None) * columns, bufferedImageArray[0].getHeight(None) * rows)
        g = bufferedImage.createGraphics()
        columnIndex = 0
        rowIndex = 0
        for index in range(0, len(bufferedImageArray)):
            if java_idiv(index, max) != 0 and java_irem(index, max) == 0:
                rowIndex = rowIndex + 1 if rowIndex != 2147483647 else -2147483648
                columnIndex = 0
            g.drawImage(bufferedImageArray[index], bufferedImageArray[index].getWidth(None) * columnIndex, bufferedImageArray[index].getHeight(None) * rowIndex, bufferedImageArray[index].getWidth(None), bufferedImageArray[index].getHeight(None), None)
            columnIndex = columnIndex + 1 if columnIndex != 2147483647 else -2147483648
        g.dispose()
        return bufferedImage
# from java.awt.Graphics2D import Graphics2D
# from java.awt.image.BufferedImage import BufferedImage
from ab.org.allbinary.media.image.ImageUtil import ImageUtil


def _BufferedImageUtil2_instance():
    return BufferedImageUtil2()

lazy_static(BufferedImageUtil2, "instance", _BufferedImageUtil2_instance)

