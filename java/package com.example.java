package com.example.ex_no_7;

import android.support.v7.app.ActionBarActivity; import android.annotation.SuppressLint;
import android.graphics.Bitmap;

import android.graphics.Canvas;
import android.graphics.Color;
import android.graphics.Paint;
import android.os.Bundle;
import android.view.Display;
import android.view.MotionEvent;

import android.view.View;
import android.view.View.OnTouchListener;
import android.widget.ImageView;
@SuppressLint("ClickableViewAccessibility")
public class MainActivity extends ActionBarActivity implements OnTouchListener { ImageView iv;
Bitmap b;

Canvas c;
Paint p;
float dx=0,dy=0,ux=0,uy=0;

@SuppressWarnings("deprecation")
@Override
protected void onCreate(Bundle savedInstanceState) {
super.onCreate(savedInstanceState);
setContentView(R.layout.activity_main);
iv=(ImageView)this.findViewById(R.id.imageView1);
Display d = getWindowManager().getDefaultDisplay();
float dw = d.getWidth();
float dh = d.getHeight();
b	= Bitmap.createBitmap((int) dw, (int) dh,Bitmap.Config.ARGB_8888);
c	= new Canvas(b);

p = new Paint();
p.setColor(Color.BLUE);
iv.setImageBitmap(b);
iv.setOnTouchListener(this);
}
@Override
public boolean onTouch(View v, MotionEvent event) {

//	TODO Auto-generated method stub int action = event.getAction(); switch (action)
{
case MotionEvent.ACTION_DOWN:

dx = event.getX();
dy = event.getY();
break;
case MotionEvent.ACTION_MOVE:
break;

case MotionEvent.ACTION_UP:
ux = event.getX();
uy = event.getY();
c.drawLine(dx, dy, ux, uy, p);
iv.invalidate();
break;
case MotionEvent.ACTION_CANCEL:

break;
default:
break;
}
return true;

}

}
