# -*- coding: utf-8 -*-
# Generated Code Do Not Modify
# package org.allbinary.animation

from __future__ import absolute_import, division, print_function, unicode_literals

from ab.java.lang.JavaRuntimeStatic import java_divide
from ab.java.lang.JavaRuntimeStatic import lazy_static


class PolygonRasterizer(object):
    instance = None
    

    @staticmethod
    def getInstance():
        return PolygonRasterizer.instance
    

    def getPixelBuffer(self, svgPath, pathX, pathY, pixelBuffer, width, height):
        from ab.org.allbinary.animation.PathParser import PathParser
        pointCount = PathParser.parsePath(svgPath, pathX, pathY, len(pathX))
        for i in range(0, len(pixelBuffer)):
            pixelBuffer[i] = 0xFFFFFFFF
        PolygonRasterizer.getInstance().fillPolygon(pathX, pathY, pointCount, pixelBuffer, width, height, 0xFFFF00FF)
        return pixelBuffer
    

    def fillPolygon(self, polyX, polyY, numPoints, buffer, width, height, colorRGB):
        from ab.org.allbinary.animation.FixedPoint import FixedPoint
        if numPoints < 3:
            return
        fixedPoint = FixedPoint.getInstance()
        x = [0] * (numPoints)
        y = [0] * (numPoints)
        minY = height
        maxY = 0
        for i in range(0, numPoints):
            x[i] = fixedPoint.toInt(polyX[i])
            y[i] = fixedPoint.toInt(polyY[i])
            if y[i] < minY:
                minY = y[i]
            if y[i] > maxY:
                maxY = y[i]
        if minY < 0:
            minY = 0
        if maxY >= height:
            maxY = height - 1
        scanlineX = [0] * (numPoints)
        for scanY in range(minY, maxY + 1):
            intersectCount = 0
            for i in range(0, numPoints):
                next = (i + 1) % numPoints
                x1 = x[i]
                y1 = y[i]
                x2 = x[next]
                y2 = y[next]
                if (y1 < scanY and y2 >= scanY) or (y2 < scanY and y1 >= scanY):
                    if y2 != y1:
                        interX = x1 + int((scanY - y1) * (x2 - x1) / (y2 - y1))
                        intersectCount = intersectCount + 1
                        scanlineX[(intersectCount - 1)] = interX
            for i in range(0, intersectCount - 1):
                for j in range(i + 1, intersectCount):
                    if scanlineX[i] > scanlineX[j]:
                        temp = scanlineX[i]
                        scanlineX[i] = scanlineX[j]
                        scanlineX[j] = temp
            for i in range(0, intersectCount, 2):
                if i + 1 >= intersectCount:
                    break
                startX = scanlineX[i]
                endX = scanlineX[i + 1]
                if startX < 0:
                    startX = 0
                if endX >= width:
                    endX = width - 1
                rowOffset = scanY * width
                for pixelX in range(startX, endX + 1):
                    buffer[rowOffset + pixelX] = colorRGB
    

    def main(self, args):
        width = 100
        height = 100
        pathX = [0] * (200)
        pathY = [0] * (200)
        pixelBuffer = [0] * (width * height)
        svgPath = "M 32.139812,81.554575 14.450128,74.294372 V 50.000034 25.705697 l 17.73231,-7.268329 C 41.935209,14.439788 49.953112,11.168898 50,11.168723 c 0.04689,-1.74e-4 8.064791,3.270238 17.817562,7.267583 l 17.73231,7.267899 V 50 74.295795 l -17.73231,7.2679 c -9.752771,3.997344 -17.789855,7.264116 -17.860188,7.259492 -0.07033,-0.0046 -8.088235,-3.275499 -17.817562,-7.268612 z"
        PolygonRasterizer.getInstance().getPixelBuffer(svgPath, pathX, pathY, pixelBuffer, width, height)


def _PolygonRasterizer_instance():
    return PolygonRasterizer()

lazy_static(PolygonRasterizer, "instance", _PolygonRasterizer_instance)

