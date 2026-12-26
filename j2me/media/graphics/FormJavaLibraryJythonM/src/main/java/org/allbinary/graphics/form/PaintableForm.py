# -*- coding: utf-8 -*-
# Generated Code Do Not Modify
# package org.allbinary.graphics.form

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import lazy_static
from ab.org.allbinary.graphics.form.ABCustomForm import ABCustomForm


@java_inherited_overloads
class PaintableForm(ABCustomForm):
    NULL_PAINTABLE_FORM = None
    def _java_defaults(self):
        vars(self).setdefault("canvasStrings", None)
        vars(self).setdefault("rectangle", None)
        vars(self).setdefault("x", 0)
        vars(self).setdefault("y", 0)
        vars(self).setdefault("formType", None)

    def _init_fields(self):
        from ab.org.allbinary.graphics.RectangleFactory import RectangleFactory
        from ab.org.allbinary.graphics.displayable.CanvasStrings import CanvasStrings
        self.canvasStrings = CanvasStrings.getInstance()
        self.rectangle = RectangleFactory.SINGLETON
        if "x" not in vars(self): self.x = 0
        if "y" not in vars(self): self.y = 0
        self.formType = FormTypeFactory.getInstance().NULL_FORM_TYPE
    

    @staticmethod
    def getNullPaintableForm():
        from ab.org.allbinary.graphics.color.BasicColorFactory import BasicColorFactory
        from ab.org.allbinary.graphics.form.item.ABCustomItem import ABCustomItem
        from ab.org.allbinary.logic.NullUtil import NullUtil
        from ab.org.allbinary.logic.string.StringUtil import StringUtil
        if PaintableForm.NULL_PAINTABLE_FORM is NullUtil.getInstance().NULL_OBJECT:
            PaintableForm.NULL_PAINTABLE_FORM = PaintableForm(StringUtil.getInstance().EMPTY_STRING, [None] * (0), BasicColorFactory.getInstance().BLACK, BasicColorFactory.getInstance().WHITE)
        return PaintableForm.NULL_PAINTABLE_FORM
    

    @java_hints(title="str", items="list[ABCustomItem]", backgroundBasicColor="BasicColor", foregroundBasicColor="BasicColor")
    def __init__(self, title, items, backgroundBasicColor, foregroundBasicColor):
        PaintableForm._java_defaults(self)
        from ab.org.allbinary.graphics.color.BasicColor import BasicColor
        from ab.org.allbinary.graphics.form.item.ABCustomItem import ABCustomItem
        super(PaintableForm, self).__init__(title, items, backgroundBasicColor, foregroundBasicColor)
        PaintableForm._init_fields(self)
        self.setSelectedIndex(0)
    

    # throws Exception
    @java_hints(rectangle="Rectangle", formType="FormType")
    def init(self, rectangle, formType):
        from ab.org.allbinary.graphics.GPoint import GPoint
        from ab.org.allbinary.graphics.Rectangle import Rectangle
        self.rectangle = rectangle
        point = self.rectangle.getPoint()
        self.x = point.getX()
        self.y = point.getY()
        self.formType = formType
    

    def getWidth(self):
        return self.rectangle.getWidth()
# from org.allbinary.graphics.GPoint import GPoint
# from org.allbinary.graphics.Rectangle import Rectangle
# from org.allbinary.graphics.RectangleFactory import RectangleFactory
# from org.allbinary.graphics.color.BasicColor import BasicColor
# from org.allbinary.graphics.color.BasicColorFactory import BasicColorFactory
# from org.allbinary.graphics.displayable.CanvasStrings import CanvasStrings
# from org.allbinary.graphics.form.item.ABCustomItem import ABCustomItem
# from org.allbinary.logic.NullUtil import NullUtil
# from org.allbinary.logic.string.StringUtil import StringUtil
from ab.org.allbinary.graphics.form.FormTypeFactory import FormTypeFactory


def _PaintableForm_NULL_PAINTABLE_FORM():
    from ab.org.allbinary.logic.NullUtil import NullUtil
    return NullUtil.getInstance().NULL_OBJECT

lazy_static(PaintableForm, "NULL_PAINTABLE_FORM", _PaintableForm_NULL_PAINTABLE_FORM)

