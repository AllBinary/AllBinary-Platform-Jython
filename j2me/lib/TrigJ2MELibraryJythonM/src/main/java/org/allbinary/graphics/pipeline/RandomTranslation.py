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
# package org.allbinary.graphics.pipeline

from __future__ import absolute_import, division, print_function, unicode_literals



class RandomTranslation(object):
    

    # throws Exception
    @staticmethod
    def getInstance(vector, howMuch):
        from ab.org.allbinary.graphics.pipeline.BasicGraphicsPipeline import BasicGraphicsPipeline
        from ab.org.allbinary.game.rand.MyRandomFactory import MyRandomFactory
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        myRandomFactory = MyRandomFactory.getInstance()
        x = -myRandomFactory.getNextInt(howMuch)
        y = myRandomFactory.getNextInt(howMuch)
        graphicsPipe = BasicGraphicsPipeline(vector)
        graphicsPipe.createMatrix()
        graphicsPipe.translate(x, y)
        return graphicsPipe.getMatrix()
# from org.allbinary.game.rand.MyRandomFactory import MyRandomFactory
# from org.allbinary.util.BasicArrayList import BasicArrayList


