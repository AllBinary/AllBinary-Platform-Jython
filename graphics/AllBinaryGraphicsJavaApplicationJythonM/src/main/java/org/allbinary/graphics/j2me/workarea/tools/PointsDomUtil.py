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
# package org.allbinary.graphics.j2me.workarea.tools

from __future__ import absolute_import, division, print_function, unicode_literals

from ab.java.lang.JavaRuntimeStatic import lazy_static


class PointsDomUtil(object):
    instance = None

    def _init_fields(self):
        self.LINES = "lines"
        self.POINTONE = "pointOne"
        self.POINTTWO = "pointTwo"
        self.ROTATEDPOINTONE = "rotatedPointOne"
        self.ROTATEDPOINTTWO = "rotatedPointTwo"
        self.LINE = "line"

    def __init__(self):
        PointsDomUtil._init_fields(self)
    

    @staticmethod
    def getInstance():
        return PointsDomUtil.instance
    

    # throws Exception
    def toDom(self, canvasDom, pointVector):
        from ab.org.allbinary.graphics.j2me.workarea.tools.PointsUtil import PointsUtil
        from ab.org.allbinary.graphics.GPoint import GPoint
        from ab.org.allbinary.graphics.PointFactory import PointFactory
        from ab.org.allbinary.graphics.j2me.workarea.WorkAreaJPanel import WorkAreaJPanel
        from ab.org.allbinary.graphics.j2me.workarea.canvas.CanvasDom import CanvasDom
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        from ab.org.w3c.dom.Node import Node
        from ab.org.w3c.dom.Document import Document
        tempPointVector = PointsUtil.getInstance().doTransforms(pointVector, float(canvasDom.getAngle()), PointFactory.getInstance().createXY(canvasDom.getDimension().getWidth(), canvasDom.getDimension().getHeight()))
        document = WorkAreaJPanel.getDocument()
        linesNode = document.createElement(self.LINES)
        size2 = tempPointVector.size()
        size = pointVector.size()
        firstPoint = None
        rotatedFirstPoint = None
        index = 0
        if index < size and index < size2:
            rotatedFirstPoint = tempPointVector.get(index)
            firstPoint = pointVector.get(index)
            index += 1
        while index < size and index < size2:
            lineNode = document.createElement(self.LINE)
            rotatedSecondPoint = tempPointVector.get(index)
            secondPoint = pointVector.get(index)
            pointOneNode = self.getPointNode(firstPoint, self.POINTONE)
            pointTwoNode = self.getPointNode(secondPoint, self.POINTTWO)
            rotatedPointOneNode = self.getPointNode(rotatedFirstPoint, self.ROTATEDPOINTONE)
            rotatedPointTwoNode = self.getPointNode(rotatedSecondPoint, self.ROTATEDPOINTTWO)
            lineNode.appendChild(pointOneNode)
            lineNode.appendChild(pointTwoNode)
            lineNode.appendChild(rotatedPointOneNode)
            lineNode.appendChild(rotatedPointTwoNode)
            firstPoint = secondPoint
            rotatedFirstPoint = rotatedSecondPoint
            linesNode.appendChild(lineNode)
            index += 1
        return linesNode
    

    def getPointNode(self, point, pointName):
        from ab.org.allbinary.graphics.GPoint import GPoint
        from ab.org.allbinary.graphics.j2me.workarea.WorkAreaJPanel import WorkAreaJPanel
        from ab.org.allbinary.math.PositionStrings import PositionStrings
        from ab.org.w3c.dom.Node import Node
        from ab.org.w3c.dom.Document import Document
        document = WorkAreaJPanel.getDocument()
        pointNode = document.createElement(pointName)
        xNode = document.createElement(PositionStrings.getInstance().X)
        xTextNode = document.createTextNode(unicode(point.getX()))
        xNode.appendChild(xTextNode)
        yNode = document.createElement(PositionStrings.getInstance().Y)
        yTextNode = document.createTextNode(unicode(point.getY()))
        yNode.appendChild(yTextNode)
        pointNode.appendChild(xNode)
        pointNode.appendChild(yNode)
        return pointNode
# from org.allbinary.graphics.GPoint import GPoint
# from org.allbinary.graphics.PointFactory import PointFactory
# from org.allbinary.graphics.j2me.workarea.WorkAreaJPanel import WorkAreaJPanel
# from org.allbinary.graphics.j2me.workarea.canvas.CanvasDom import CanvasDom
# from org.allbinary.math.PositionStrings import PositionStrings
# from org.allbinary.util.BasicArrayList import BasicArrayList
# from org.w3c.dom.Node import Node
# from org.w3c.dom.Document import Document


def _PointsDomUtil_instance():
    return PointsDomUtil()

lazy_static(PointsDomUtil, "instance", _PointsDomUtil_instance)

