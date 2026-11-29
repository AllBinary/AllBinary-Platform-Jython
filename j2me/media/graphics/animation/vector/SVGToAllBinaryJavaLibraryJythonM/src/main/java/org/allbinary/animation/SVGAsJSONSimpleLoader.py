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
# package org.allbinary.animation

from __future__ import absolute_import, division, print_function, unicode_literals

import math
from ab.java.lang.System import System
from ab.java.lang.JavaRuntimeStatic import java_equals
from ab.java.lang.JavaRuntimeStatic import java_divide
import traceback
from ab.java.lang.JavaRuntimeStatic import lazy_static


class SVGAsJSONSimpleLoader(object):
    instance = None

    def _init_fields(self):
        from ab.org.allbinary.graphics.GraphicsStrings import GraphicsStrings
        from ab.org.allbinary.logic.math.PrimitiveIntUtil import PrimitiveIntUtil
        from ab.org.allbinary.math.PositionStrings import PositionStrings
        self.graphicsStrings = GraphicsStrings.getInstance()
        self.shapeTypeFactory = ShapeTypeFactory.getInstance()
        self.KEY_SVG = "svg"
        self.KEY_X1 = "x1"
        self.KEY_Y1 = "y1"
        self.KEY_X2 = "x2"
        self.KEY_Y2 = "y2"
        self.KEY_CX = "cx"
        self.KEY_CY = "cy"
        self.KEY_R = "r"
        self.KEY_X = PositionStrings.getInstance().X
        self.KEY_Y = PositionStrings.getInstance().Y
        self.ERROR_PARSE_SVG_JSON = "Unable to parse SVG JSON"
        self.ERROR_MISSING_KEY_PREFIX = "Missing key: "
        self.ERROR_INVALID_NUMBER_PREFIX = "Invalid number for key: "
        self.ERROR_EXPECTED_OBJECT_PREFIX = "Expected object for: "
        self.EMPTY_POINTS = PrimitiveIntUtil.getTwoDimensionalArrayInstance()
        self.SHAPE_SEPARATOR = [1000, 1000]
        self.CIRCLE_SEGMENTS = 16

    def __init__(self):
        SVGAsJSONSimpleLoader._init_fields(self)
    

    @staticmethod
    def getInstance():
        return SVGAsJSONSimpleLoader.instance
    

    # throws Exception
    def load(self, svgAsJson):
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        from ab.org.allbinary.util.BasicArrayListD import BasicArrayListD
        from ab.org.json.me.JSONException import JSONException
        from ab.org.json.me.JSONObject import JSONObject
        if svgAsJson is None:
            return self.EMPTY_POINTS
        try:
            root = JSONObject(svgAsJson)
            svgValue = root.opt(self.KEY_SVG)
            svg = (root if svgValue is None else self.asObject(svgValue, self.KEY_SVG))
            pointVector = BasicArrayListD()
            objectArray = svg.keysAsArray()
            size = len(objectArray)
            for index in range(0, size):
                key = objectArray[index]
                value = svg.opt(key)
                if java_equals(self.shapeTypeFactory.KEY_LINE, key):
                    self.addShapes(pointVector, value, self.shapeTypeFactory.LINE)
                elif java_equals(self.shapeTypeFactory, key):
                    self.addShapes(pointVector, value, self.shapeTypeFactory.CIRCLE)
                elif java_equals(self.shapeTypeFactory.KEY_RECT, key) or java_equals(self.shapeTypeFactory.KEY_RECTANGLE, key):
                    self.addShapes(pointVector, value, self.shapeTypeFactory.RECTANGLE)
            return self.toPoints(pointVector)
        except JSONException as e:
            raise ValueError(self.ERROR_PARSE_SVG_JSON, e)
    

    # throws Exception
    def addShapes(self, pointVector, value, shapeType):
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        from ab.org.json.me.JSONArray import JSONArray
        if isinstance(value, JSONArray):
            array = value
            size = array.length()
            for index in range(0, size):
                self.addShape(pointVector, array.opt(index), shapeType)
        else:
            self.addShape(pointVector, value, shapeType)
    

    # throws Exception
    def addShape(self, pointVector, value, shapeType):
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        from ab.org.json.me.JSONObject import JSONObject
        shape = self.asObject(value, shapeType.getName())
        if shapeType == self.shapeTypeFactory.LINE:
            self.addLine(pointVector, shape)
        elif shapeType == self.shapeTypeFactory.CIRCLE:
            self.addCircle(pointVector, shape)
        else:
            self.addRectangle(pointVector, shape)
    

    # throws Exception
    def addLine(self, pointVector, line):
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        from ab.org.json.me.JSONObject import JSONObject
        self.addPoint(pointVector, self.readInt(line, self.KEY_X1), self.readInt(line, self.KEY_Y1))
        self.addPoint(pointVector, self.readInt(line, self.KEY_X2), self.readInt(line, self.KEY_Y2))
        self.addSeparator(pointVector)
    

    # throws Exception
    def addCircle(self, pointVector, circle):
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        from ab.org.json.me.JSONObject import JSONObject
        cx = self.readInt(circle, self.KEY_CX)
        cy = self.readInt(circle, self.KEY_CY)
        radius = self.readInt(circle, self.KEY_R)
        for index in range(0, self.CIRCLE_SEGMENTS + 1):
            angle = java_divide((math.pi * 2.0 * index), self.CIRCLE_SEGMENTS)
            x = int(int(math.floor(cx + (math.cos(angle) * radius) + 0.5)))
            y = int(int(math.floor(cy + (math.sin(angle) * radius) + 0.5)))
            self.addPoint(pointVector, x, y)
        self.addSeparator(pointVector)
    

    # throws Exception
    def addRectangle(self, pointVector, rectangle):
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        from ab.org.json.me.JSONObject import JSONObject
        x = self.readInt(rectangle, self.KEY_X, 0)
        y = self.readInt(rectangle, self.KEY_Y, 0)
        width = self.readInt(rectangle, self.graphicsStrings.WIDTH)
        height = self.readInt(rectangle, self.graphicsStrings.HEIGHT)
        self.addPoint(pointVector, x, y)
        self.addPoint(pointVector, x + width, y)
        self.addPoint(pointVector, x + width, y + height)
        self.addPoint(pointVector, x, y + height)
        self.addPoint(pointVector, x, y)
        self.addSeparator(pointVector)
    

    def addPoint(self, pointVector, x, y):
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        pointVector.add([x, y])
    

    def addSeparator(self, pointVector):
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        pointVector.add([self.SHAPE_SEPARATOR[0], self.SHAPE_SEPARATOR[1]])
    

    # throws Exception
    def readInt_j2(self, anyType, key):
        from ab.org.json.me.JSONObject import JSONObject
        value = anyType.get(key)
        if value is None:
            raise ValueError(self.ERROR_MISSING_KEY_PREFIX + key)
        return self.toInt(value, key)
    

    def readInt_j3(self, anyType, key, defaultValue):
        from ab.org.json.me.JSONObject import JSONObject
        try:
            if anyType.has(key):
                value = anyType.get(key)
                return self.toInt(value, key)
        except Exception as e:
            traceback.print_exception(e)
        return defaultValue

    def readInt(self, *args):
        implementation = SVGAsJSONSimpleLoader.__dict__.get("readInt_j" + unicode(len(args)))
        if implementation is not None: return implementation.__get__(self, SVGAsJSONSimpleLoader)(*args)
        return super(SVGAsJSONSimpleLoader, self).readInt(*args)
    

    def toInt(self, value, key):
        if isinstance(value, Number):
            return int(int(math.floor(float((value)) + 0.5)))
        if isinstance(value, basestring):
            return int(int(math.floor(float(value) + 0.5)))
        raise ValueError(self.ERROR_INVALID_NUMBER_PREFIX + key)
    

    def asObject(self, value, name):
        from ab.org.json.me.JSONObject import JSONObject
        if isinstance(value, JSONObject):
            return value
        raise ValueError(self.ERROR_EXPECTED_OBJECT_PREFIX + name)
    

    def toPoints(self, pointVector):
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        if pointVector.size() == 0:
            return self.EMPTY_POINTS
        points = [[0] * (2) for _ in range(pointVector.size())]
        for index in range(0, pointVector.size()):
            point = pointVector.get(index)
            points[index] = point
        return points
    

    # throws Exception
    @staticmethod
    def main(args):
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        from ab.org.allbinary.string.CommonSeps import CommonSeps
        svgAsJson = "{\"svg\": {\n" + "    \"rect\": {\n" + "        \"width\": 20,\n" + "        \"fill\": \"#008c00\",\n" + "        \"height\": 20\n" + "    },\n" + "    \"xmlns\": \"http://www.w3.org/2000/svg\",\n" + "    \"width\": 20,\n" + "    \"height\": 20\n" + "}}\n"
        points = SVGAsJSONSimpleLoader.getInstance().load(svgAsJson)
        stringBuilder = StringMaker()
        size = len(points)
        for index in range(0, size):
            size2 = len(points[index])
            for index2 in range(0, size2):
                stringBuilder.appendint(int(points[index][index2]))
                stringBuilder.append(CommonSeps.getInstance().COMMA)
        print(unicode(stringBuilder))
# from org.allbinary.graphics.GraphicsStrings import GraphicsStrings
# from org.allbinary.logic.math.PrimitiveIntUtil import PrimitiveIntUtil
# from org.allbinary.logic.string.StringMaker import StringMaker
# from org.allbinary.math.PositionStrings import PositionStrings
# from org.allbinary.string.CommonSeps import CommonSeps
# from org.allbinary.util.BasicArrayList import BasicArrayList
# from org.allbinary.util.BasicArrayListD import BasicArrayListD
# from org.json.me.JSONArray import JSONArray
# from org.json.me.JSONException import JSONException
# from org.json.me.JSONObject import JSONObject
from ab.org.allbinary.animation.ShapeTypeFactory import ShapeTypeFactory


def _SVGAsJSONSimpleLoader_instance():
    return SVGAsJSONSimpleLoader()

lazy_static(SVGAsJSONSimpleLoader, "instance", _SVGAsJSONSimpleLoader_instance)

