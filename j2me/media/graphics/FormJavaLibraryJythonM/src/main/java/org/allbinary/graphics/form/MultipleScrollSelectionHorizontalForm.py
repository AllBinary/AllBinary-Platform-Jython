# -*- coding: utf-8 -*-
# Generated Code Do Not Modify
# package org.allbinary.graphics.form

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_super_call
from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_predicate
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import java_substring, java_last_index_of, java_split, java_get_bytes, java_new_string, java_int_to_string
from ab.java.lang.JavaRuntimeStatic import java_bases
from ab.org.allbinary.graphics.font.UpdateMyFontInterface import UpdateMyFontInterface
from ab.org.allbinary.graphics.form.ScrollSelectionForm import ScrollSelectionForm


@java_inherited_overloads
class MultipleScrollSelectionHorizontalForm(object):
    __metaclass__ = __import__("ab.java.lang.JavaRuntimeStatic", fromlist=["java_class_with_bases"]).java_class_with_bases(java_bases(ScrollSelectionForm, UpdateMyFontInterface))
    def _java_defaults(self):
        vars(self).setdefault("rectPaintable", None)
        vars(self).setdefault("multipleScrollSelectionHorizontalFormTypeItemIndexPaintable", None)
        vars(self).setdefault("backgroundColor", 0)
        vars(self).setdefault("myFontProcessor", None)
        vars(self).setdefault("logged", False)
        vars(self).setdefault("fontHeight", 0)

    def _init_fields(self):
        from ab.org.allbinary.graphics.color.BasicColorFactory import BasicColorFactory
        from ab.org.allbinary.graphics.font.UpdateMyFontProcessor import UpdateMyFontProcessor
        from ab.org.allbinary.graphics.paint.NullPaintable import NullPaintable
        self.rectPaintable = NullPaintable.getInstance()
        self.multipleScrollSelectionHorizontalFormTypeItemIndexPaintable = ItemIndexPaintable.getInstance()
        self.backgroundColor = int(BasicColorFactory.getInstance().TRANSPARENT_GREY)
        self.myFontProcessor = UpdateMyFontProcessor(self)
        self.logged = False
        self.fontHeight = 0
    

    # throws Exception
    @staticmethod
    @java_hints(title="str", items="list[ABCustomItem]", rectangle="Rectangle", formType="FormType", border="int", backgroundBasicColor="BasicColor", foregroundBasicColor="BasicColor")
    def createForm(title, items, rectangle, formType, border, backgroundBasicColor, foregroundBasicColor):
        from ab.org.allbinary.graphics.form.ItemPaintableFactory import ItemPaintableFactory
        from ab.org.allbinary.graphics.Rectangle import Rectangle
        from ab.org.allbinary.graphics.color.BasicColor import BasicColor
        from ab.org.allbinary.graphics.form.item.ABCustomItem import ABCustomItem
        scrollSelectionForm = MultipleScrollSelectionHorizontalForm(title, items, ItemPaintableFactory.getInstance(), border, backgroundBasicColor, foregroundBasicColor)
        scrollSelectionForm.init(rectangle, formType)
        return scrollSelectionForm
    

    @java_hints(title="str", items="list[ABCustomItem]", formPaintableFactory="ItemPaintableFactory", border="int", backgroundBasicColor="BasicColor", foregroundBasicColor="BasicColor")
    def __init__(self, title, items, formPaintableFactory, border, backgroundBasicColor, foregroundBasicColor):
        MultipleScrollSelectionHorizontalForm._java_defaults(self)
        from ab.org.allbinary.graphics.form.MultipleScrollSelectionFormRectPaintable import MultipleScrollSelectionFormRectPaintable
        from ab.org.allbinary.J2MEUtil import J2MEUtil
        from ab.org.allbinary.graphics.color.BasicColor import BasicColor
        from ab.org.allbinary.graphics.form.item.ABCustomItem import ABCustomItem
        super(MultipleScrollSelectionHorizontalForm, self).__init__(title, items, formPaintableFactory, border, 3, backgroundBasicColor, foregroundBasicColor)
        MultipleScrollSelectionHorizontalForm._init_fields(self)
        if java_predicate(J2MEUtil, "isJ2ME") or java_predicate(J2MEUtil, "isHTML"):
            pass
        else:
            self.rectPaintable = MultipleScrollSelectionFormRectPaintable(self)
    

    @java_hints(graphics="Graphics")
    def fillRect(self, graphics):
        from ab.javax.microedition.lcdui.Graphics import Graphics
        graphics.setColor(self.backgroundColor)
        graphics.fillRect(self.x, self.y, self.rectangle.getWidth(), self.rectangle.getHeight())
    

    # throws Exception
    @java_hints(rectangle="Rectangle", formType="FormType")
    def init(self, rectangle, formType):
        from ab.org.allbinary.graphics.form.FormTypeFactory import FormTypeFactory
        from ab.org.allbinary.graphics.form.MultipleScrollSelectionFormVerticalPaintable import MultipleScrollSelectionFormVerticalPaintable
        from ab.org.allbinary.graphics.form.MultipleScrollSelectionFormHorizontalPaintable import MultipleScrollSelectionFormHorizontalPaintable
        from ab.org.allbinary.graphics.Rectangle import Rectangle
        java_super_call(super(MultipleScrollSelectionHorizontalForm, self), "init", rectangle, formType)
        formTypeFactory = FormTypeFactory.getInstance()
        if formType is formTypeFactory.HORIZONTAL_FORM:
            self.multipleScrollSelectionHorizontalFormTypeItemIndexPaintable = MultipleScrollSelectionFormHorizontalPaintable(self)
        elif formType is formTypeFactory.VERTICAL_CENTER_FORM:
            self.multipleScrollSelectionHorizontalFormTypeItemIndexPaintable = MultipleScrollSelectionFormVerticalPaintable(self)
        elif formType is formTypeFactory.NULL_FORM_TYPE:
            pass
        else:
            raise Exception(formTypeFactory.UNK)
    

    @java_hints(graphics="Graphics")
    def updateMeasurement(self, graphics):
        from ab.javax.microedition.lcdui.Font import Font
        from ab.javax.microedition.lcdui.Graphics import Graphics
        from ab.org.allbinary.graphics.font.MyFontProcessor import MyFontProcessor
        font = graphics.getFont()
        self.fontHeight = font.getHeight()
        self.myFontProcessor = MyFontProcessor.getInstance()
    

    # throws Exception
    @java_hints(graphics="Graphics", index="int", item="ABCustomItem", dx="int", dy="int")
    def paintHorizontal(self, graphics, index, item, dx, dy):
        from ab.javax.microedition.lcdui.Graphics import Graphics
        from ab.org.allbinary.graphics.form.item.ABCustomItem import ABCustomItem
        dx2 = self.paintItem(graphics, index, item, dx, dy) + self.border
        self.paintable.paint(graphics, index, dx, dy)
        dx = dx2
        return dx
    

    # throws Exception
    @java_hints(graphics="Graphics", index="int", item="ABCustomItem", dx="int", dy="int")
    def paintVertical(self, graphics, index, item, dx, dy):
        from ab.javax.microedition.lcdui.Graphics import Graphics
        from ab.org.allbinary.graphics.form.item.ABCustomItem import ABCustomItem
        self.paintItem(graphics, index, item, dx, dy)
        self.paintable.paint(graphics, index, dx, dy)
        return dx
    

    def getStartIndex(self):
        return self.getSelectedIndex()
    

    @java_hints(graphics="Graphics")
    def paint(self, graphics):
        from ab.javax.microedition.lcdui.Graphics import Graphics
        from ab.org.allbinary.graphics.form.item.ABCustomItem import ABCustomItem
        from ab.org.allbinary.logic.communication.log.PreLogUtil import PreLogUtil
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        try:
            self.myFontProcessor.process(graphics)
            start = self.getStartIndex()
            size = self.size()
            dx = self.x
            dy = self.y
            self.rectPaintable.paint(graphics)
            graphics.drawString(self.getTitle(), self.x, (_jw if [_jw for _jw in (self.y - self.fontHeight,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000), 0)
            item = None
            for index in range(start, size):
                item = self.get(index)
                if dx >= self.rectangle.getMaxX():
                    if self.logged:
                        pass
                    else:
                        self.logged = True
                        PreLogUtil.put(unicode(StringMaker().append("painting beyond maxx: ").appendint(int(self.rectangle.getMaxX()))), self, self.canvasStrings.PAINT)
                dx = self.multipleScrollSelectionHorizontalFormTypeItemIndexPaintable.paint(graphics, index, item, dx, dy)
        except (Exception, __import__('java.lang', fromlist=['Exception']).Exception) as e:
            PreLogUtil.put(self.commonStrings.EXCEPTION, self, self.canvasStrings.PAINT)
# from javax.microedition.lcdui.Font import Font
# from javax.microedition.lcdui.Graphics import Graphics
# from org.allbinary.J2MEUtil import J2MEUtil
# from org.allbinary.graphics.Rectangle import Rectangle
# from org.allbinary.graphics.color.BasicColor import BasicColor
# from org.allbinary.graphics.color.BasicColorFactory import BasicColorFactory
# from org.allbinary.graphics.font.MyFontProcessor import MyFontProcessor
# from org.allbinary.graphics.font.UpdateMyFontProcessor import UpdateMyFontProcessor
# from org.allbinary.graphics.form.item.ABCustomItem import ABCustomItem
# from org.allbinary.graphics.paint.NullPaintable import NullPaintable
# from org.allbinary.graphics.paint.Paintable import Paintable
# from org.allbinary.logic.communication.log.PreLogUtil import PreLogUtil
# from org.allbinary.logic.string.StringMaker import StringMaker
from ab.org.allbinary.graphics.form.ItemIndexPaintable import ItemIndexPaintable


